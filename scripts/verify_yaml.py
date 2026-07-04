#!/usr/bin/env python3
# verify_yaml.py — 校验 SKILL.md 的 YAML Frontmatter 格式
import os
import sys
import yaml

def verify_file(p):
    if not os.path.exists(p):
        print(f"Error: {p} does not exist.")
        return False
        
    with open(p, 'r', encoding='utf-8') as f:
        content = f.read()
        
    lines = content.splitlines()
    if not lines or lines[0].strip() != '---':
        print(f"Error: {p} does not start with '---'.")
        return False
        
    yaml_lines = []
    found_end = False
    for line in lines[1:]:
        if line.strip() == '---':
            found_end = True
            break
        yaml_lines.append(line)
        
    if not found_end:
        print(f"Error: {p} does not have a closing '---'.")
        return False
        
    yaml_text = '\n'.join(yaml_lines)
    try:
        data = yaml.safe_load(yaml_text)
        if not data:
            print(f"Error: {p} YAML frontmatter is empty.")
            return False
        name = data.get('name')
        desc = data.get('description')
        if not name:
            print(f"Error: {p} is missing 'name' in frontmatter.")
            return False
        if not desc:
            print(f"Error: {p} is missing 'description' in frontmatter.")
            return False
        print(f"PASS: {p} (name: {name})")
        return True
    except Exception as e:
        print(f"Error: {p} YAML parsing failed: {e}")
        return False

if __name__ == '__main__':
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    skill_path = os.path.join(root_dir, 'SKILL.md')
    if verify_file(skill_path):
        print("YAML Verification successful.")
        sys.exit(0)
    else:
        print("YAML Verification failed.")
        sys.exit(1)
