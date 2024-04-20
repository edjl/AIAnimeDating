import os
import re
import random
import config
import firebase_admin
from firebase_admin import credentials, firestore, storage


cred = credentials.Certificate(config.jsonCertificateFile)
firebase_admin.initialize_app(cred, {
    'storageBucket': config.storageBucket
})


def find_filename_by_number(number):
    for filename in os.listdir(config.imgFolder):
        if filename.startswith(str(number) + '_') and filename.endswith('.png'):
            return filename
    return None


def uploadItem(localId, firebaseId):
    bucket = storage.bucket()
    fileName = find_filename_by_number(localId)
    local_image_path = config.imgFolder + "/" + fileName
    firebaseFolder = int((firebaseId - 1) / 1000)
    firebaseStorageId = (firebaseId - 1) % 1000 + 1
    destination_blob_name = "images/" + str(firebaseFolder) + "/" + str(firebaseStorageId) + ".png"

    blob = bucket.blob(destination_blob_name)
    blob.upload_from_filename(local_image_path)


    db = firestore.client()
    parts = re.split(r'[_.]', fileName)
    parts = parts[:-1]

    data = {
        "Image": {
            "Action": config.action,
            "Eyes": {
                "Color": parts[3].capitalize()
            },
            "Hair": {
                "Color": parts[2].capitalize(),
                "Length": parts[1] == "long"
            },
            "Skin": {
                "Tone": parts[4] == "dark"
            },
            "Species": parts[5].capitalize()
        },
        "Text": {
            "Constellation": random.choice(config.constellations),
            "Job": random.choice(config.jobs),
            "Name": random.choice(config.names)
        }
    }
    doc_ref = db.collection(config.collection).document(str(firebaseId))
    doc_ref.set(data)

    print("Uploaded img " + str(localId) + " to " + str(firebaseId))


def upload300():
    random_list = random.sample(range(1, 301), 300)
    for i in range(1, 301):
        uploadItem(random_list[i-1], 300 * (config.batchNum - 1) + i)



upload300()
#uploadItem(119, 81)