import os
import sys
import random
import requests
import config


def download_image(args):
    id, hairLength, hairColor, eyeColor, skinTone, species = args
    action = config.actionLink

    # Go to https://perchance.org/ai-anime-generator to generate and get userKey (Inspect -> Network)

    cacheBust = random.random()
    userKey = "093f06854e9994632e31b647b91eaf05dd2cb06e608b904fa8e0c75da701eb7c"

    # Make Image
    # <hairLength> <hairColor> hair, (symmetric <eyeColor> eyes with pupils), (<skinTone>-skin) <species> girl <action>
    #text = hairLength + "%20" + hairColor + "%20hair%2C%20(symmetric%20" + eyeColor + "%20eyes with pupils)%2C%20(" + skinTone + "-skin)%20" + species + "%20girl%20" + action

    #<hairLength> <hairColor> hair, <eyeColor> eyes, <skinTone> skin, <species> girl <action>
    text = hairLength + "%20" + hairColor + "%20hair%2C%20" + eyeColor + "%20eyes%2C%20" + skinTone + "%20skin%2C%20girl%20with%20cat%20ears%20" + action
    if species == "elf":
        text = hairLength + "%20" + hairColor + "%20hair%2C%20" + eyeColor + "%20eyes%2C%20" + skinTone + "%20skin%2C%20" + species + "%20girl%20" + action
    elif species == "human":
        text = hairLength + "%20" + hairColor + "%20hair%2C%20" + eyeColor + "%20eyes%2C%20" + skinTone + "%20skin%2C%20girl%20" + action

    url = "https://image-generation.perchance.org/api/generate?"
    url += "prompt=(anime%20art%20of%20" + text + "%3A1.2)"
    url += "%2C%20masterpiece%2C%204k%2C%20best%20quality%2C%20anime%20art%2C%20(anime%20art%3A0.1)&seed=-1&resolution=512x768&guidanceScale=7"
    url += "&negativePrompt=(worst%20quality%2C%20low%20quality%3A1.3)%2C%20mismatched%20eyes%2C%20child%2C%20nudity%2C%20low%20angle%20shot%2C%20low-quality%2C%20deformed%2C%20text%2C%20poorly%20drawn%2C%20hilariously%20bad%20drawing%2C%20bad%203D%20render"
    url += "&channel=ai-anime-generator&subChannel=public&userKey=" + userKey
    url += "&adAccessCode=ab6b5fac184535507df2ced3a4df82cce1db18ea325b4f12f44d36604e6b7444&requestId=0.016663292895597426&v=5dd43feed8b4e85ee891f7b733f0930b4a884f4dd45b3f84bdf9e48388f6e6a8"
    url += "&__cacheBust=" + str(cacheBust)
    response = requests.get(url)

    if response.status_code != 200:
        print("First GET Error:", response.status_code)
        return
    data = response.json()
    image_id = str(data.get('imageId', ''))

    # Download Image
    
    url = "https://image-generation.perchance.org/api/downloadTemporaryImage?imageId="
    url += image_id
    response = requests.get(url)

    if response.status_code != 200:
        print("Second GET Error:", response.status_code)
        return
    if not os.path.exists(config.imgFolder):
        os.makedirs(config.imgFolder)

    with open(os.path.join(config.imgFolder, f"" + str(id) + "_" + hairLength + "_" + hairColor + "_" + eyeColor + "_" + skinTone + "_" + species + ".png"), "wb") as f:
        f.write(response.content)

    print("Downloaded image " + str(id))
    



def download300():
    hairLengths = ["short", "long"]
    hairColors = ["red", "yellow", "green", "blue", "purple"]
    eyeColors = ["red", "yellow", "green", "blue", "purple"]
    skinTones = ["light", "dark"]
    specieses = ["human", "elf", "cat"]
    
    id = 1
    current_directory = os.path.dirname(os.path.realpath(__file__))
    for hairLength in hairLengths:
        for hairColor in hairColors:
            for eyeColor in eyeColors:
                for skinTone in skinTones:
                    for species in specieses:

                        folder_path = os.path.join(current_directory, config.imgFolder)

                        files = os.listdir(folder_path)
                        matching_files = [file for file in files if file.startswith(str(id) + "_")]

                        if not matching_files:
                            download_image((id, hairLength, hairColor, eyeColor, skinTone, species))
                        id += 1
    
# 1 <= id <= 300
def download1 (id):
    id -= 1
    hairLengths = ["short", "long"]
    hairColors = ["red", "yellow", "green", "blue", "purple"]
    eyeColors = ["red", "yellow", "green", "blue", "purple"]
    skinTones = ["light", "dark"]
    specieses = ["human", "elf", "cat"]

    download_image((
                    id + 1, 
                    hairLengths[int(id / 150)], 
                    hairColors[int(id / 30) % 5], 
                    eyeColors[int(id / 6) % 5], 
                    skinTones[int(id / 3) % 2], 
                    specieses[id % 3]
                ))



# Usage: python3 webscrape.py <300 / 1 <[1,300]>>

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 webscrape.py <300 / 1 <[1,300]>>")
        sys.exit(1)

    arg1 = sys.argv[1]

    if arg1 == "300":
        download300()
    elif len(sys.argv) < 3:
        print("Usage: python3 webscrape.py 1 <[1,300]>")
        sys.exit(1)
    else:
        arg2 = sys.argv[2]
        if 1 <= int(arg2) and int(arg2) <= 300:
            download1(int(arg2))
        else:
            print("Invalid parameter. Please enter an integer [1,300].")
            sys.exit(1)




