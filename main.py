from pathlib import Path

user_path = input('write a path (with /!!)  --- ')


def check_is_catalog():
    catalog = Path(user_path)
    for subdir in catalog.iterdir():
        if subdir.is_dir():
            print(f"{subdir} is a dir")
            files = subdir.rglob("*")
            for f in files:
                print(f"---------{f}")
        else:
            print(f'{subdir} is not dir!')
    
check_is_catalog()