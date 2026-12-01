from pathlib import Path
import shutil
import json

config_json_source = Path('./src/config.json')
config_json_init_source = Path('./config_init.json')

run_setup = not config_json_source.is_file()
source_exists = config_json_init_source.is_file()
if(run_setup and source_exists):
    print('Copying Config Init')
    shutil.copy2(config_json_init_source, config_json_source)
else:
    if(not source_exists):
        print('Config Init json does not exist, it must be obtained from the repo first')
    else:
        try:
            with open(config_json_source, "r+", encoding="utf-8") as config_file:
                config_data = json.load(config_file)
                needs_to_run_setup = config_data['runSetup']

                if(needs_to_run_setup):
                    print("Running setup...")
                    config_data['runSetup'] = not needs_to_run_setup

                    with open(config_json_source, "w", encoding="utf-8") as config_file:
                        json.dump(config_data, config_file, indent=4)

                else:
                    print("Setup already completed, moving on.")

        except FileNotFoundError:
            print("The file was not found.")
        except json.JSONDecodeError as e:
            print(f"Invalid JSON format: {e}")