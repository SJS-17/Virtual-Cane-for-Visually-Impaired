
import os
import base64
import requests

from flask import Flask, render_template, jsonify
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask
app = Flask(__name__)

# Initialize OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ESP32 address
ESP32_URL = os.getenv("ESP32_URL")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/describe", methods=["POST"])
def describe():

    try:

        # ----------------------------------
        # 1. Capture photograph from ESP32
        # ----------------------------------

        print("Requesting photograph from ESP32...")

        response = requests.get(
            f"{ESP32_URL}/capture",
            timeout=20
        )

        response.raise_for_status()

        image_bytes = response.content

        print("Photograph received!")


        # ----------------------------------
        # 2. Convert photograph to Base64
        # ----------------------------------

        image_base64 = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        image_data_url = (
            f"data:image/jpeg;base64,{image_base64}"
        )


        # ----------------------------------
        # 3. Send photograph to vision LLM
        # ----------------------------------

        print("Analyzing photograph...")

        ai_response = client.responses.create(

            model="gpt-4.1-mini",

            instructions=(
                "You are a visual assistant helping a visually "
                "impaired person understand their surroundings. "
                "Describe the important objects, people, obstacles, "
                "and spatial relationships visible in the image. "
                "Prioritize nearby obstacles and useful navigation "
                "information. Be concise, natural, and clear. "
                "Do not claim to know distances or directions "
                "that cannot be determined from the image. "
                "If something is uncertain, say so."
            ),

            input=[{
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": (
                            "Describe what is visible in this "
                            "photograph."
                        )
                    },
                    {
                        "type": "input_image",
                        "image_url": image_data_url,
                        "detail": "high"
                    }
                ]
            }]
        )

        description = ai_response.output_text

        print("Description generated:")
        print(description)


        # ----------------------------------
        # 4. Convert description to speech
        # ----------------------------------

        print("Generating speech...")

        audio_response = client.audio.speech.create(

            model="gpt-4o-mini-tts",

            voice="coral",

            input=description,

            instructions=(
                "Speak clearly and naturally. "
                "Use a calm, helpful tone. "
                "Speak at a moderate pace."
            ),

            response_format="mp3"
        )

        audio_bytes = audio_response.read()

        audio_base64 = base64.b64encode(
            audio_bytes
        ).decode("utf-8")


        # ----------------------------------
        # 5. Return results to web application
        # ----------------------------------

        return jsonify({

            "success": True,

            "description": description,

            "image": image_base64,

            "audio": audio_base64

        })


    except Exception as error:

        print("Error:", error)

        return jsonify({

            "success": False,

            "error": str(error)

        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5001,
        debug=False
    )
