import os
import yaml

def check_files(directory):
    issues = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file == "challenge.yml" or file == "challenge.yaml" or file.endswith(".gzevent"):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = list(yaml.safe_load_all(f))
                        for doc in content:
                            if not isinstance(doc, dict):
                                continue
                            if file.endswith('.yml') or file.endswith('.yaml'):
                                # Check RSCTF specific fields (port/instance settings)
                                if 'expose' in doc:
                                    expose = doc['expose']
                                    if isinstance(expose, dict):
                                        if 'port' in expose:
                                            # port should be an integer
                                            if not isinstance(expose['port'], int):
                                                issues.append(f"{filepath}: 'expose.port' must be an integer, got {type(expose['port'])}")
                                        if 'tcp' in expose:
                                            # deprecated or specific to ctfcli, check format
                                            pass
                                if 'type' in doc:
                                    pass
                except Exception as e:
                    issues.append(f"{filepath}: YAML Parsing Error: {e}")
                    
    return issues

if __name__ == "__main__":
    import yaml
    try:
        issues = check_files(".")
        if issues:
            print("ISSUES FOUND:")
            for issue in issues:
                print(issue)
        else:
            print("ALL FILES OK.")
    except Exception as e:
        print(f"Script Error: {e}")
