from src.prompts.zero_few_shot import run_zer_few_shot
from src.prompts.chain_of_thought import run_chain_of_thougth
from src.prompts.prompt_template import run_prompt_template

def main():
    # run_zer_few_shot()
    # run_chain_of_thougth()
    run_prompt_template()

    print("\nEjecución completada")

if __name__ == "__main__":
    main() 