def print_section(title, content="", width=60):
    print("\\n" + "=" * width)
    print(title.center(width))
    print("=" * width)
    if content:
        print(f"\\n{content}\\n")

def print_stage_results(stage_name, results, label_prefix=""):
    print_section(f"🧠 {stage_name}")
    
    for model_name, result in results.items():
        print(f"----- {label_prefix} ({model_name}) -----")
        print(result)
        print("\\n")