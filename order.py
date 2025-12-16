path_to_folders = "../save_phone/"
folders_target = [ "Amelie", "appart", "backgrounds", "barcelond",
                  "camille2", "chats", "cheer", "Cnam", "cnam_1",
                  "coloc", "Cousins", "eid", "famille", "gougane barra",
                  "hiddenAlbum", "impr", "insta", "instagram", "IUT", "James",
                  "kop1", "Louise", "meme", "Messages", "Messenger", "Moi",
                  "Paint", "recettes", "Reddit", "Screenshots", "Snapchat",
                  "St patrick", "Strasbourg", "tatoo", "TeamPulse", "temp",
                  "tempppp", "test", "testtt", "Teuf"]

folders_source = ["whatimage", "whatvideo"]

def delete_given_file(path_file):
    import os
    try:
        os.remove(path_file)
        print(f"Deleted file: {path_file}")
    except Exception as e:
        print(f"Error deleting file {path_file}: {e}")

# find every file that is in a folders_source, and also in any folders_target
def find_duplicate_files():
    for folder_target in folders_target:
        for folder_source in folders_source:
            import os
            path_target = os.path.join(path_to_folders, folder_target)
            path_source = os.path.join(path_to_folders, folder_source)
            if not os.path.exists(path_target) or not os.path.exists(path_source):
                print(f"Path does not exist: {path_target} or {path_source}")
                continue
            files_target = set(os.listdir(path_target))
            files_source = set(os.listdir(path_source))
            duplicate_files = files_target.intersection(files_source)
            for file_name in duplicate_files:
                path_file_to_delete = os.path.join(path_source, file_name)
                print(f"Duplicate file found: {path_file_to_delete}")
                #delete_given_file(path_file_to_delete)
    
    
find_duplicate_files()