from deepface import DeepFace

img_path = "C:\Users\RAHUL\Desktop\antispoofing\db";

DeepFace.extract_faces(img_path = img_path,anti_spoofing = True)


face_objs = DeepFace.extract_faces(img_path= img_path, anti_spoofing = True)

assert face_objs[0].get("is_real") is True, "spoof attack detected"

DeepFace.verify(img1_path="C:\Users\RAHUL\Desktop\antispoofing\db\img1.jpeg",img2_path="C:\Users\RAHUL\Desktop\antispoofing\db\im1.jpeg")

DeepFace.verify(img1_path="C:\Users\RAHUL\Desktop\antispoofing\db\img1.jpeg",img2_path="C:\Users\RAHUL\Desktop\antispoofing\db\im1.jpeg",anti_spoofing = True)

DeepFace.find(img_path="C:\user\img-1.jpeg",db_path="C:\Users\RAHUL\Desktop\antispoofing\db")


DeepFace.find(img_path="C:\user\img-1.jpeg",db_path="C:\Users\RAHUL\Desktop\antispoofing\db",anti_spoofing = True)

DeepFace.analyze(img_path="C:\user\img-1.jpeg")


DeepFace.analyze(img_path="C:\user\img-1.jpeg",anti_spoofing = True)