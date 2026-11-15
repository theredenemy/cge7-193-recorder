# cge7-193-recorder : source_functions.py Copyright (C) 2025  TheRedEnemy
# NOTE: I Need To Clean This Code Up
import consolelogger
import processchecklib
import os
import time
import hashlib
import dateutil
import win32_functions
import winsound
import fileinuse_functions
def download_file(url, filename):
    import requests
    file_data = requests.get(url, allow_redirects=True)
    open(filename, 'wb').write(file_data.content)
    return filename

def run_cmd(cmd, process_name):
    import os
    import pydirectinput
    import pyautogui
    import time
    win32_functions.set_focus_win32(process_name, retry_limit=10)
    pydirectinput.FAILSAFE = False
    pyautogui.FAILSAFE = False
    pydirectinput.press('F7')
    time.sleep(0.1)
    pyautogui.write(cmd)
    time.sleep(0.1)
    pydirectinput.press('enter')
    pydirectinput.press('F6')

def chat(msg, process_name):
    import os
    import pydirectinput
    import pyautogui
    import time
    
    win32_functions.set_focus_win32(process_name)
    pydirectinput.FAILSAFE = False
    pyautogui.FAILSAFE = False
    time.sleep(3)
    pydirectinput.press('y')
    time.sleep(1)
    pyautogui.write(msg)
    time.sleep(1)
    pydirectinput.press('enter')
    
def move_demos(gamedir, demosdirname, demofilesdirname="demofiles"):
    import os
    import time
    import shutil
    import pathlib
    print("\nMoving Demos")
    maindir = os.getcwd()
    demosint = 0
    allowed_extensions = ['.dem', '.json']
    if not os.path.isabs(demosdirname):
        demosdir = os.path.join(gamedir, demosdirname)
    else:
        demosdir = demosdirname
    if not os.path.isdir(demosdir):
        print("NO DEMOS DIR")
        return False
    dircheck = os.listdir(demosdir)
    if len(dircheck) == 0:
        return False


    if os.path.isdir(demofilesdirname) == False:
        os.mkdir(demofilesdirname)
    if os.path.isdir(demosdir) == True:
        for filename in os.listdir(demosdir):
            filepath = os.path.join(demosdir, filename)
            if os.path.isfile(filepath) == True:
                fileext = pathlib.Path(filepath).suffix
                if fileext == ".dem":
                    demosint += 1
                if fileext in allowed_extensions:
                    file_time = os.path.getctime(filepath)
                    file_ti_c = time.ctime(file_time)
                    file_c = time.strptime(file_ti_c)
                    date = time.strftime("%Y-%m-%d", file_c)
                    hour = time.strftime("%H", file_c)
                    datedir = os.path.join(demofilesdirname, date)
                    hourdir = os.path.join(demofilesdirname, date, f"hour-{hour}")
                    print("Checking File Lock...")
                    while True:
                        if not fileinuse_functions.is_file_in_use(filepath):
                            break
                        time.sleep(1)
                    if os.path.isdir(datedir) == False:
                        os.mkdir(datedir)
                    if os.path.isdir(hourdir) == False:
                        os.mkdir(hourdir)
                    if os.path.isfile(os.path.join(hourdir, filename)) == True:
                        os.remove(os.path.join(hourdir, filename))
                    shutil.move(filepath, os.path.join(hourdir, filename))
                    print(f"Moved {filename} to {os.path.join(hourdir, filename)}")
                else:
                    print(f"skip {filename}")
    else:
        print("nope")
    print(f"Done Moving Demos: {demosint} New Demos")
    
                    
def get_pid(process_name):
    import psutil
    pid = None
    
    for proc in psutil.process_iter(['pid', 'name']):
        if proc.info['name'].lower() == process_name.lower():
            pid = proc.info['pid']
            return pid
def set_focus(process_name):
    # Forward Old Function To the new one
    func_data = win32_functions.set_focus_win32(process_name)
    return func_data
def set_focus_old(process_name):
    from pywinauto import Application
    import time
    pid = get_pid(process_name)
    endloop = 0
    while (endloop <= 0):
        try:
            app = Application().connect(process=pid)
            app.top_window().set_focus()
            endloop = 1
        except RuntimeError:
            print("Game Not Responding")
            time.sleep(3)


def start_game(gamedir, logfilename, appid, process_name, gamelogs_dir):
    import fileinuse_functions
    logfile = os.path.join(gamedir, logfilename)
    os.system(f"taskkill /f /im {process_name}")
    while(fileinuse_functions.is_file_in_use(logfile) == True):
        pass
    consolelogger.logstart(gamedir, logfilename, gamelogs_dir)
    lastmodtime = os.path.getmtime(logfile)
    endloop1 = 0
    endloop2 = 0
    count1 = 0
    time.sleep(3)
    print(f"Starting AppID: {appid}")
    os.system(f"start steam://rungameid/{appid}")
    print("wait")
    while (endloop1 < 1):
        if processchecklib.process_check(process_name) == True:
            endloop1 = 1
    while (endloop2 < 1):
        if not lastmodtime == os.path.getmtime(logfile):
            conlist = consolelogger.consolelog(gamedir, logfilename)
            nextline = conlist[-1]
            lastmodtime = os.path.getmtime(logfile)
            if "GAME START" in conlist:
                print('Game Has Started')
                set_focus(process_name)
                time.sleep(3)
                endloop2 = 1
            conlist = consolelogger.consolelog(gamedir, logfilename, nextline)
            nextline = conlist[-1]
            lastmodtime = os.path.getmtime(logfile)
    while True:
        print(f"{count1} : ", end='\r')
        run_cmd("echo GAME ONLINE", process_name)
        if not lastmodtime == os.path.getmtime(logfile):
                conlist = consolelogger.consolelog(gamedir, logfilename)
                nextline = conlist[-1]
                lastmodtime = os.path.getmtime(logfile)
                if "GAME ONLINE" in conlist:
                    winsound.Beep(frequency=600, duration=500)
                    print('Game Is Online')
                    win32_functions.set_focus_win32(process_name)
                    time.sleep(3)
                    break
        conlist = consolelogger.consolelog(gamedir, logfilename, nextline)
        nextline = conlist[-1]
        lastmodtime = os.path.getmtime(logfile)
        count1 = count1 + 1
        time.sleep(3)




def connect_to_server(process_name, server_ip, server_port, source_tv=True, use_server_password=False, password="password"):
    import socket
    import ipaddress
    import a2s
    import traceback
    try:
        if ipaddress.ip_address(server_ip):
            ip = server_ip
    except ValueError:
        try:
            ip = socket.gethostbyname(server_ip)
        except socket.gaierror:
            return False
    try:
        address = ip, server_port
        info = a2s.info(address)
    except Exception as e:
        if not type(e).__name__ == "TimeoutError":
            if type(e).__name__ == "ConnectionResetError":
                print("ConnectionReset")
                return False
            error = traceback.format_exc()
            print(error)
        return False
    if source_tv == True:
        port = info.stv_port
        if port == None:
            return False
    else:
        port = server_port
    print(f"join {ip}:{port}")
    winsound.Beep(frequency=590, duration=500)
    if use_server_password:
        run_cmd(f"connect {ip}:{port}; password {password}", process_name)
    else:
        run_cmd(f"connect {ip}:{port}", process_name)
    time.sleep(5)
    return True

def reset_game(gamedir, logfilename, appid, process_name, logfile, gamelogs_dir, download_dir, maps_dir, fastdl, mapdatafile, lastmodtime, nextline, inserver, send_discord_webhook=False, webhook_url=None):
    import fileinuse_functions
    
    # RESET GAME AND LOGS BREAK
    # Make a Clean Exit of tf2 Why Did I Not Do This??
    run_cmd("exit", process_name)
    # Wait
    time.sleep(1.5)
    os.system(f"taskkill /f /im {process_name}")
    while(fileinuse_functions.is_file_in_use(logfile) == True):
        pass
    time.sleep(5)
    consolelogger.logstart(gamedir, logfilename)
    check_for_map_updates(gamedir, os.path.join(gamedir, download_dir, maps_dir), fastdl, mapdatafile, send_discord_webhook=send_discord_webhook, webhook_url=webhook_url)
    lastmodtime = os.path.getmtime(logfile)
    start_game(gamedir, logfilename, appid, process_name, gamelogs_dir)
    set_focus(process_name)
    lastmodtime = os.path.getmtime(logfile)
    conlist = consolelogger.consolelog(gamedir, logfilename)
    nextline = conlist[-1]
    inserver = 0
    return lastmodtime, nextline, inserver
def move_map(filepath, dir, new_map_url=None):
    import shutil
    import pathlib
    map = pathlib.Path(filepath).stem
    file_time = os.path.getmtime(filepath)
    file_ti_c = time.ctime(file_time)
    file_c = time.strptime(file_ti_c)
    date = time.strftime("%Y-%m-%d", file_c)
    hour = time.strftime("%H", file_c)
    datedir = os.path.join(dir, date)
    hourdir = os.path.join(dir, date, f"hour-{hour}")
    filename = os.path.basename(filepath)
    if os.path.isdir(datedir) == False:
        os.mkdir(datedir)
    if os.path.isdir(hourdir) == False:
        os.mkdir(hourdir)
    if os.path.isfile(f"{hourdir}\\{filename}") == True:
        number = 0
        while True:
            if os.path.isdir(f"{map}_{number}") == False:
                break
            else:
                number = number + 1
        os.mkdir(os.path.join(hourdir, f"{map}_{number}"))
        shutil.move(filepath, os.path.join(hourdir, f"{map}_{number}", filename))
        print(f"Moved {filename} to {os.path.join(hourdir, f"{map}_{number}", filename)}")
        if not new_map_url:
            new_map_dir = os.path.join(hourdir, f"{map}_new", f"{map}_{number}")
            
            os.makedirs(new_map_dir)
            download_file(new_map_url, os.path.join(new_map_dir, filename))
    else:
        new_map_dir = os.path.join(hourdir, f"{map}_new", map)
        os.makedirs(new_map_dir)
        download_file(new_map_url, os.path.join(new_map_dir, filename))
        shutil.move(filepath, f"{hourdir}\\" )
        print(f"Moved {filename} to {hourdir}\\{filename} ")
def check_for_map_updates(gamedir, maps_dir, fastdl, mapdatafile, send_discord_webhook=False, webhook_url=None):
    import pathlib
    import requests
    import map_data_functions
    import shutil
    import traceback
    cgemaps_dir = "cgemaps"
    tempdir = os.path.join(cgemaps_dir, "temp")
    if os.path.isdir(cgemaps_dir) == False:
        os.mkdir(cgemaps_dir)
    if fastdl == "False":
        return False
    allowed_extensions = ['.bsp', '.nav']
    if os.path.isdir(maps_dir) == False:
        return False
    mapsdir1 = os.path.join(gamedir, maps_dir)
    dircheck = os.listdir(mapsdir1)
    if len(dircheck) == 0:
        return False
    try:
        for filename in os.listdir(mapsdir1):
            print(filename)
            filepath = os.path.join(mapsdir1, filename)
            fileext = pathlib.Path(filepath).suffix
            map = pathlib.Path(filepath).stem
        
            if fileext in allowed_extensions:
                #time.sleep(0.1)
                url = f"{fastdl}/maps/{filename}"
                header = requests.head(url)
                if header.status_code == 200:
                    date_string = header.headers.get('Last-Modified')
                    dt = dateutil.parser.parse(date_string)
                    unix_time = dt.timestamp()
                    last_updated = map_data_functions.read_data(mapdatafile, map, "last_updated", is_float=True)
                    checksum = map_data_functions.read_data(mapdatafile, map, "checksum")
                    if last_updated == False or checksum == False:
                        if os.path.isdir(tempdir) == True:
                            shutil.rmtree(tempdir)
                        os.mkdir(tempdir)
                        map_download_temp = os.path.join(tempdir, f"{map}_download{fileext}")
                        download_file(url, map_download_temp)
                        basename = os.path.basename(map_download_temp)
                        map_download_md5 = hashlib.md5(open(map_download_temp, 'rb').read()).hexdigest()
                        map_md5 = hashlib.md5(open(filepath, 'rb').read()).hexdigest()
                        if not map_md5 == map_download_md5:
                            
                            map_data_functions.set_data(mapdatafile, map, "last_updated", unix_time)
                            map_data_functions.set_data(mapdatafile, map, "checksum", map_download_md5)
                            move_map(filepath, cgemaps_dir)
                            shutil.move(map_download_temp, filepath)
                        else:
                            print(f"NEW MAP : {filename}")
                            winsound.Beep(frequency=600, duration=900)
                            if send_discord_webhook:
                                data = {"content": f"NEW MAP : {filename}"}
                                req = requests.post(webhook_url, json=data)
                                if req.status_code == "204":
                                    print("SENT")
                            map_data_functions.set_data(mapdatafile, map, "last_updated", unix_time)
                            map_data_functions.set_data(mapdatafile, map, "checksum", map_md5)
                        last_updated = map_data_functions.read_data(mapdatafile, map, "last_updated", is_float=True)
                        checksum = map_data_functions.read_data(mapdatafile, map, "checksum")
                        continue
                else:
                    print(header.status_code)
                    continue
                

                        
                if not last_updated == unix_time:
                    print(f"UPDATE: {filename}")
                    winsound.Beep(frequency=600, duration=900)
                    if send_discord_webhook:
                        data = {"content": f"MAP UPDATE : {filename}"}
                        req = requests.post(webhook_url, json=data)
                        if req.status_code == "204":
                            print("SENT")
                    tempdir = f"{cgemaps_dir}\\temp"
                    if os.path.isdir(tempdir) == True:
                        shutil.rmtree(tempdir)
                    os.mkdir(tempdir)
                    map_download_temp = os.path.join(tempdir, f"{map}_download{fileext}")
                    download_file(url, map_download_temp)
                    basename = os.path.basename(map_download_temp)
                    map_download_md5 = hashlib.md5(open(map_download_temp, 'rb').read()).hexdigest()
                    if not checksum == map_download_md5:
                        map_data_functions.set_data(mapdatafile, map, "last_updated", unix_time)
                        map_data_functions.set_data(mapdatafile, map, "checksum", map_download_md5)
                        move_map(filepath, cgemaps_dir, url)
                        shutil.move(map_download_temp, filepath)
                    else:
                        map_data_functions.set_data(mapdatafile, map, "last_updated", unix_time)
            else:
                print(f"skip {filename}")
    except Exception as e:
        print(type(e).__name__)
        error = traceback.format_exc()
        print(error)
        return False
    if os.path.isdir(tempdir) == True:
        shutil.rmtree(tempdir)
    return True



    
    
        
        
      
    
    
    
    

                               
                
            