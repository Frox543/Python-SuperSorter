import os
import shutil

# Run To Create Folders If Your Using This First Time

SOURCE_DIR = "Converter - Normal"
RESULT_DIR = "Results"

os.makedirs(SOURCE_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)

PhotoFormats = [".jpg",".jpeg",".jpe",".jif",".jfif",".jfi", ".png",".gif",".webp",".tiff",".tif",".psd", ".raw",".arw",".cr2",".nrw",".k25", ".bmp",".dib",".heif",".heic",".ind",".indd",".indt", ".jp2",".j2k",".jpf",".jpx",".jpm",".mj2",".svg",".svgz",".ai",".eps" ]
MusicFormats = [ ".mp3",".wav",".wave",".aiff",".aif",".aifc", ".flac",".alac",".ape",".wv", ".aac",".m4a",".m4b",".m4p", ".ogg",".oga",".opus",".spx", ".wma", ".amr",".awb", ".mid",".midi",".kar", ".ra",".rm", ".caf", ".pcm", ".dsd",".dsf",".dff", ".au",".snd", ".vox", ".tta", ".8svx", ".mpc", ".ac3",".eac3", ".dts", ".mlp", ".atrac", ".aax" ]
VideoFormats = [ ".mp4",".m4v",".mkv",".avi",".mov",".qt", ".wmv",".flv",".f4v", ".webm", ".mpeg",".mpg",".mpe", ".3gp",".3g2", ".ts",".mts",".m2ts", ".vob", ".ogv", ".rm",".rmvb", ".asf", ".divx" ]
DocumentFormats = [ ".txt",".md",".rtf", ".pdf", ".doc",".docx", ".odt", ".ppt",".pptx", ".odp", ".xls",".xlsx", ".ods", ".csv", ".tex", ".epub",".mobi",".azw" ]
ArchiveFormats = [ ".zip",".rar",".7z", ".tar",".gz",".tgz", ".bz2",".xz", ".iso", ".cab", ".arj", ".lz",".lzma", ".zst" ]
ExecutableFormats = [ ".exe",".msi", ".bat",".cmd", ".sh", ".app", ".apk", ".ipa", ".jar", ".run" ]
CodeFormats = [ ".py",".js",".ts", ".java",".c",".cpp",".h", ".cs", ".php", ".rb", ".go", ".rs", ".swift", ".kt", ".lua", ".html",".css",".scss", ".json",".xml",".yaml",".yml" ]
Model3DFormats = [ ".obj",".fbx",".stl", ".dae",".3ds", ".blend", ".glb",".gltf", ".ply", ".step",".stp", ".iges",".igs" ]
FontFormats = [ ".ttf",".otf", ".woff",".woff2", ".eot", ".pfb",".pfm" ]

FORMAT_MAP = {
    "Photos": PhotoFormats,
    "Music": MusicFormats,
    "Videos": VideoFormats,
    "Documents": DocumentFormats,
    "Archives": ArchiveFormats,
    "Executables": ExecutableFormats,
    "Codes": CodeFormats,
    "3DModels": Model3DFormats,
    "Fonts": FontFormats
}

RawFiles = []

for folder in FORMAT_MAP:
    os.makedirs(os.path.join(RESULT_DIR, folder), exist_ok=True)

for file in os.listdir(SOURCE_DIR):
    file_path = os.path.join(SOURCE_DIR, file)
    RawFiles.append(file)

    if not os.path.isfile(file_path):
        continue

    file_lower = file.lower()

    for folder, formats in FORMAT_MAP.items():
        i = 0
        while i < len(formats) -1:
            if file_lower.endswith(formats[i]):
                        shutil.move(
                            file_path,
                            os.path.join(RESULT_DIR, folder, file)
                        )
                        print("File",file,"Sended To",RESULT_DIR+"/"+folder+"/"+file)
                        break
            else:
                 i+=1
                 continue
print("\n"+"="*70)
print("Generation Ended Successfully")
