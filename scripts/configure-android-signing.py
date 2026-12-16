from pathlib import Path
import os

gradle = Path("android/app/build.gradle")
text = gradle.read_text()
if "signingConfigs {" not in text:
    marker = "    buildTypes {"
    signing = """    signingConfigs {
        release {
            storeFile file(System.getenv('KEYSTORE_FILE'))
            storePassword System.getenv('KEYSTORE_PASSWORD')
            keyAlias System.getenv('KEY_ALIAS')
            keyPassword System.getenv('KEY_PASSWORD')
        }
    }

"""
    if marker not in text:
        raise SystemExit("Could not locate buildTypes block in generated Android Gradle file")
    text = text.replace(marker, signing + marker, 1)
    text = text.replace("        release {", "        release {\n            signingConfig signingConfigs.release", 1)
gradle.write_text(text)
