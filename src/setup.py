from pathlib import Path
import shutil
import json
from datasets import Dataset, load_dataset
from huggingface_hub import login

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

                    hf_token_key = 'hf_token'
                    if not hf_token_key in config_data or config_data[hf_token_key] == '':
                        token = input("No HuggingFace token found, please enter your HuggingFace token here: ")
                        config_data[hf_token_key] = token
                        with open(config_json_source, "w", encoding="utf-8") as config_file:
                            json.dump(config_data, config_file, indent=4)

                    login(token=config_data[hf_token_key])
                    streamed_dataset = load_dataset(
                        "ILSVRC/imagenet-1k",
                        split="train",
                        streaming=False
                    )

                    subset = Dataset.from_list(list(streamed_dataset.take(100)))
                    subset.save_to_disk("./data/imagenet-1k-100-samples")
                    
                    # config_data['runSetup'] = not needs_to_run_setup

                    # with open(config_json_source, "w", encoding="utf-8") as config_file:
                    #     json.dump(config_data, config_file, indent=4)

                else:
                    print("Setup already completed, moving on.")

        except FileNotFoundError as e:                                                                           
                import traceback                                                                                     
                traceback.print_exc()                                                                                
                print(f"The file was not found: {e}") 
        except json.JSONDecodeError as e:
            print(f"Invalid JSON format: {e}")