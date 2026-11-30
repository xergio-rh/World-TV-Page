import os, glob, json, re

def get_schema_defaults(section_type):
    fpath = f"shopify-theme/sections/{section_type}.liquid"
    if not os.path.exists(fpath):
        return {}
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    m = re.search(r"\{%\s*schema\s*%\}(.*?)\{%\s*endschema\s*%\}", content, re.DOTALL)
    if not m:
        return {}
    try:
        schema = json.loads(m.group(1))
        defaults = {}
        for s in schema.get("settings", []):
            sid = s.get("id")
            sdef = s.get("default")
            if sid and sdef is not None:
                defaults[sid] = sdef
        return defaults
    except Exception as e:
        print(f"Error parsing schema for {section_type}: {e}")
        return {}

def update_templates():
    template_files = sorted(glob.glob("shopify-theme/templates/page.*.json"))
    for tpath in template_files:
        with open(tpath, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except Exception as e:
                print(f"Error reading {tpath}: {e}")
                continue
        
        modified = False
        sections = data.get("sections", {})
        for sec_key, sec_data in sections.items():
            stype = sec_data.get("type")
            if not stype:
                continue
            defaults = get_schema_defaults(stype)
            if not defaults:
                continue
            
            cur_settings = sec_data.get("settings", {})
            for k, v in defaults.items():
                if k not in cur_settings:
                    cur_settings[k] = v
                    modified = True
            sec_data["settings"] = cur_settings
        
        if modified:
            with open(tpath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"Updated settings in {tpath}")
        else:
            print(f"No changes needed in {tpath}")

update_templates()

