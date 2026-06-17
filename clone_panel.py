import subprocess
import ast
import shutil
import os

def run(cmd):
    return subprocess.check_output(cmd, shell=True, text=True).strip()

def main():
    print("Backing up current applets to ~/cinnamon-applets-backup.txt...")
    applets_str = run("gsettings get org.cinnamon enabled-applets")
    with open("/home/sahil/cinnamon-applets-backup.txt", "w") as f:
        f.write(applets_str)

    applets = ast.literal_eval(applets_str)
    new_applets = [a for a in applets if not a.startswith('panel3:')]
    panel1_applets = [a for a in applets if a.startswith('panel1:')]

    try:
        max_id = max([int(a.split(':')[-1]) for a in applets])
    except ValueError:
        max_id = 100

    new_id = max_id + 1
    base_dir = "/home/sahil/.config/cinnamon/spices"

    for a in panel1_applets:
        parts = a.split(':')
        applet_id = parts[3]
        old_inst = parts[4]
        
        parts[0] = 'panel3'
        parts[4] = str(new_id)
        new_applets.append(':'.join(parts))
        
        old_file = os.path.join(base_dir, applet_id, f"{old_inst}.json")
        new_file = os.path.join(base_dir, applet_id, f"{new_id}.json")
        
        if os.path.exists(old_file):
            print(f"Copying config for {applet_id}: {old_inst} -> {new_id}")
            shutil.copy2(old_file, new_file)
            
        new_id += 1

    new_applets_str = str(new_applets)
    print("Applying new panel configuration...")
    run(f"gsettings set org.cinnamon enabled-applets \"{new_applets_str}\"")
    print("Success! Please restart Cinnamon (Alt+F2 -> r -> Enter).")

if __name__ == "__main__":
    main()
