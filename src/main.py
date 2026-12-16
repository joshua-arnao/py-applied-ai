from src.prompts.zero_few_shot import run_zer_few_shot
from src.prompts.chain_of_thought import run_chain_of_thougth
from src.prompts.prompt_template import run_prompt_template
from src.prompts.json import run_json_mode
from src.prompts.news_extractor import run_news_extractor
from src.prompts.news_extrator_api import run_news_extractor_api

def main():
    # run_zer_few_shot()
    # run_chain_of_thougth()
    # run_prompt_template()
    # run_json_mode()
    # run_news_extractor()
    run_news_extractor_api()

    print("\nEjecución completada")

if __name__ == "__main__":
    main() 