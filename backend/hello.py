# import os
# os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

# from deepface import DeepFace

from deepface import DeepFace

# DeepFace.stream(db_path = ".", enable_face_analysis = False)
DeepFace.stream(db_path = ".", enable_face_analysis = False, anti_spoofing = True)


# # anti spoofing test in face detection
# face_objs = DeepFace.extract_faces(img_path="C:/Users/RAHUL/Desktop/antispoofing/db/Rahul-1.jpeg", anti_spoofing = True)
# assert all(face_obj["is_real"] is True for face_obj in face_objs)

# # anti spoofing test in real time analysis
# DeepFace.stream(db_path = "C:/Users/RAHUL/Desktop/antispoofing/db", anti_spoofing = True)