import glob, re, os

# List of files to process
section_files = sorted(glob.glob('shopify-theme/sections/*.liquid'))
landing_prefixes = ['cs-', 'ml-', 'res-', 'ino-', 'ama-', 'cit-', 'cm-', 'sf-', 'cnx-']
target_files = [f for f in section_files if any(os.path.basename(f).startswith(p) for p in landing_prefixes)]

print(f"Processing {len(target_files)} landing section files...")

def process_file(filepath):
    content = open(filepath, 'r', encoding='utf-8').read()
    
    # Split schema and style
    # We only want to transform HTML markup in the body, outside {% style %}...{% endstyle %}
    schema_parts = re.split(r'({%\s*schema\s*%}.*?{%\s*endschema\s*%})', content, flags=re.DOTALL)
    
    transformed_parts = []
    for part in schema_parts:
        if part.strip().startswith('{% schema') or part.strip().startswith('{%\n  schema'):
            # Keep schema untouched so schema defaults stay intact!
            transformed_parts.append(part)
        else:
            # Transform the body
            body = part
            
            # Pattern 1: <TAG class="xyz">{{ section.settings.VAR | default: '...' }}</TAG>
            # where TAG is span, p, h1, h2, h3, h4, h5, strong, small, em
            def repl_elem(match):
                indent = match.group(1)
                tag = match.group(2)
                attrs = match.group(3)
                var = match.group(4)
                return (
                    f"{indent}{{% if section.settings.{var} != blank %}}\n"
                    f"{indent}  <{tag}{attrs}>{{{{ section.settings.{var} }}}}</{tag}>\n"
                    f"{indent}{{% endif %}}"
                )

            # Match single-line elements: (\s*)<([a-zA-Z0-9]+)(\s+[^>]*)?>\{\{\s*section\.settings\.([a-zA-Z0-9_-]+)\s*\|\s*default:[^}]+\}\}<\/\2>
            # Avoid matching inside style blocks
            style_blocks = re.findall(r'{%-?\s*style\s*-?%}.*?{%-?\s*endstyle\s*-?%}', body, flags=re.DOTALL)
            
            # Placeholder replacement for styles
            placeholders = {}
            for idx, sb in enumerate(style_blocks):
                ph = f"___STYLE_BLOCK_{idx}___"
                placeholders[ph] = sb
                body = body.replace(sb, ph)

            # Apply pattern 1
            elem_regex = re.compile(
                r'^([ \t]*)<([a-zA-Z0-9]+)([^>]*)>\{\{\s*section\.settings\.([a-zA-Z0-9_-]+)\s*\|\s*default:[^}]+?\}\}<\/\2>',
                re.MULTILINE
            )
            body = elem_regex.sub(repl_elem, body)

            # Pattern 2: Multiline <p class="...">\n{{ section.settings.VAR | default: '...' }}\n</p>
            def repl_multiline_p(match):
                indent = match.group(1)
                tag = match.group(2)
                attrs = match.group(3)
                var = match.group(4)
                return (
                    f"{indent}{{% if section.settings.{var} != blank %}}\n"
                    f"{indent}  <{tag}{attrs}>\n"
                    f"{indent}    {{{{ section.settings.{var} }}}}\n"
                    f"{indent}  </{tag}>\n"
                    f"{indent}{{% endif %}}"
                )

            multiline_regex = re.compile(
                r'^([ \t]*)<([a-zA-Z0-9]+)([^>]*)>\s*\n\s*\{\{\s*section\.settings\.([a-zA-Z0-9_-]+)\s*\|\s*default:[^}]+?\}\}\s*\n\s*<\/\2>',
                re.MULTILINE
            )
            body = multiline_regex.sub(repl_multiline_p, body)

            # Pattern 3: Any remaining {{ section.settings.VAR | default: '...' }}
            # For remaining occurrences (like in textareas or plain values), replace with {{ section.settings.VAR }}
            # so that if the user empties it, it doesn't revert to the default string!
            def repl_remaining(match):
                var = match.group(1)
                return f"{{{{ section.settings.{var} }}}}"

            body = re.sub(r'\{\{\s*section\.settings\.([a-zA-Z0-9_-]+)\s*\|\s*default:[^}]+?\}\}', repl_remaining, body)

            # Restore styles
            for ph, sb in placeholders.items():
                body = body.replace(ph, sb)

            transformed_parts.append(body)

    new_content = "".join(transformed_parts)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

count = 0
for f in target_files:
    process_file(f)
    count += 1

print(f"Successfully transformed {count} section files!")

