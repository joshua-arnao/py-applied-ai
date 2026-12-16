from src.prompts.zero_few_shot import run_zer_few_shot
from src.prompts.chain_of_thought import run_chain_of_thougth
from src.prompts.prompt_template import run_prompt_template
from src.prompts.json_mode import run_json_mode

def main():
    # run_zer_few_shot()
    # run_chain_of_thougth()
    # run_prompt_template()
    run_json_mode()

    print("\nEjecución completada")

if __name__ == "__main__":
    main() 