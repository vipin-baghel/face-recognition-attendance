import os
import cv2
import numpy as np
import csv
from datetime import datetime
import pandas as pd
from deepface import DeepFace

# Create necessary directories
os.makedirs('known_faces', exist_ok=True)
os.makedirs('attendance', exist_ok=True)

# Load or initialize known face encodings and names
known_face_encodings = []
known_face_names = []
attendance_file = 'attendance/attendance.csv'

# Initialize DeepFace model
model_name = 'VGG-Face'  # You can change this to 'Facenet', 'OpenFace', 'DeepFace', etc.
model = DeepFace.build_model(model_name)

# Function to load known faces from the known_faces directory
def load_known_faces():
    global known_face_encodings, known_face_names
    known_face_encodings = []
    known_face_names = []
    
    for filename in os.listdir('known_faces'):
        if filename.endswith(('.jpg', '.jpeg', '.png')):
            image_path = f'known_faces/{filename}'
            try:
                # Get face embedding
                embedding = DeepFace.represent(
                    img_path=image_path,
                    model_name=model_name,
                    enforce_detection=True
                )
                if embedding:
                    known_face_encodings.append(embedding[0]['embedding'])
                    known_face_names.append(os.path.splitext(filename)[0])
                    print(f"Loaded {filename}")
            except Exception as e:
                print(f"Error processing {filename}: {str(e)}")
    
    print(f"Loaded {len(known_face_names)} known faces")

# Function to mark attendance
def mark_attendance(name):
    today = datetime.now().strftime('%Y-%m-%d')
    time = datetime.now().strftime('%H:%M:%S')
    
    # Create or load attendance file
    if not os.path.exists(attendance_file):
        with open(attendance_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Name', 'Date', 'Time'])
    
    # Check if already marked today
    df = pd.read_csv(attendance_file)
    today_attendance = df[(df['Name'] == name) & (df['Date'] == today)]
    
    if today_attendance.empty:
        with open(attendance_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([name, today, time])
        print(f"Attendance marked for {name} at {time}")
    else:
        print(f"{name} is already marked present today")

def main():
    # Load known faces
    load_known_faces()
    
    if not known_face_encodings:
        print("No known faces found. Please add face images to the 'known_faces' directory.")
        return
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    print("Starting face detection. Press 'q' to quit.")
    
    # For tracking attendance
    marked_attendance = set()
    
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue
            
        # Convert the BGR image to RGB
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        annotated_image = image.copy()
        
        try:
            # Detect faces with relaxed detection
            faces = DeepFace.extract_faces(
                img_path=rgb_image,
                enforce_detection=False,  # Don't raise error if no face found
                detector_backend='opencv',
                align=False
            )
            
            for face in faces:
                if 'confidence' not in face or face['confidence'] < 0.6:  # Skip low confidence detections
                    continue
                    
                # Get face location
                x, y, w, h = face['facial_area']['x'], face['facial_area']['y'], \
                            face['facial_area']['w'], face['facial_area']['h']
                
                # Ensure the face region is valid
                if w <= 0 or h <= 0:
                    continue
                    
                # Draw rectangle around the face
                cv2.rectangle(annotated_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
                
                if known_face_encodings:
                    # Extract face region with boundary checks
                    face_img = rgb_image[max(0,y):min(y+h, rgb_image.shape[0]), 
                                      max(0,x):min(x+w, rgb_image.shape[1])]
                    
                    if face_img.size == 0:  # Skip if face region is invalid
                        continue
                        
                    try:
                        # Get face embedding for the detected face
                        face_embedding = DeepFace.represent(
                            img_path=face_img,
                            model_name=model_name,
                            enforce_detection=False
                        )
                        
                        if not face_embedding or not face_embedding[0].get('embedding'):
                            continue
                            
                        # Find the best match among known faces
                        best_similarity = 0.6  # Minimum similarity threshold
                        best_match = None
                        
                        for i, known_encoding in enumerate(known_face_encodings):
                            # Calculate cosine similarity
                            similarity = np.dot(known_encoding, face_embedding[0]['embedding']) / (
                                np.linalg.norm(known_encoding) * np.linalg.norm(face_embedding[0]['embedding'])
                            )
                            
                            # Update best match if this one is better
                            if similarity > best_similarity:
                                best_similarity = similarity
                                best_match = known_face_names[i]
                        
                        # If a match is found and confidence is high enough
                        if best_match and best_match not in marked_attendance:
                            print(f"Debug - Best match: {best_match} (similarity: {best_similarity:.2f})")
                            mark_attendance(best_match)
                            marked_attendance.add(best_match)
                            print(f"Recognized: {best_match} (similarity: {best_similarity:.2f})")
                            
                            # Create the attendance directory if it doesn't exist
                            os.makedirs(os.path.dirname(attendance_file), exist_ok=True)
                            
                            # Display the name
                            cv2.putText(annotated_image, best_match, 
                                      (x, y - 10),
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                            
                    except Exception as e:
                        print(f"Error in face recognition: {str(e)}")
            
            # Show the output
            cv2.imshow('Face Recognition', annotated_image)
            
            # Break the loop if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                    
        except Exception as e:
            print(f"Error in face detection: {str(e)}")
            
    # Release the webcam and close windows
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
