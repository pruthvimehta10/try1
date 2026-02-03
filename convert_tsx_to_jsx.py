import os
import re
from pathlib import Path

def convert_tsx_to_jsx(content):
    """
    Convert TSX content to JSX by removing TypeScript-specific syntax
    while preserving all React functionality
    """
    
    # Remove import type statements first (keep regular imports)
    # Match: import type { ... } from '...'
    content = re.sub(
        r"import\s+type\s+\{[^}]*\}\s+from\s+['\"][^'\"]*['\"];?\n?",
        "",
        content
    )
    
    # Remove interface definitions - they're TypeScript-only
    # Match: interface Name { ... } with nested braces support
    content = re.sub(
        r"^(export\s+)?interface\s+\w+\s*(?:<[^>]*>)?\s*\{(?:[^{}]|(\{[^{}]*\}))*\}\s*\n?",
        "",
        content,
        flags=re.MULTILINE
    )
    
    # Remove type keyword definitions (full line)
    # Match: type Name = something;
    content = re.sub(
        r"^(export\s+)?type\s+\w+[^=]*=\s*[^;]+;?\s*\n?",
        "",
        content,
        flags=re.MULTILINE
    )
    
    # Remove type annotations like <HTMLVideoElement>, <number[]>, etc
    # But be careful not to remove JSX angle brackets
    # Only remove when they're after useRef or similar
    content = re.sub(
        r"useRef<[^>]*>\(",
        "useRef(",
        content
    )
    
    # Remove all remaining <>-based type annotations
    # Pattern: variable<Type> or ref<HTMLElement> etc
    # This pattern matches <...> when NOT part of JSX (i.e., not after /)
    content = re.sub(
        r"(?<![/>])<\w+(?:,\s*\w+)*(?:\[\])?>\s*(?=[(/])",
        "",
        content
    )
    
    # Remove typed generic parameters in function params: (param: Type<X>[])
    # This handles: (param: Type), (param: Type[]), (param: Type<X>)
    content = re.sub(
        r":\s*\w+(?:<[^>]*>)?(?:\[\])?\s*(?=[,\)\[])",
        "",
        content
    )
    
    # Remove React.FC and similar type exports
    # Match: export const Component: React.FC<Props> = 
    content = re.sub(
        r":\s*React\.FC<[^>]*>\s*(?==)",
        "",
        content
    )
    
    # Clean up React imports - remove TypeScript types from React
    content = re.sub(
        r",\s*(?:ReactNode|ReactElement|ReactFragment|FC|FunctionComponent|ReactHTMLAttributes|HTMLAttributes|CSSProperties|ChangeEvent|FormEvent|MouseEvent|KeyboardEvent|FocusEvent|Dispatch|SetStateAction|Ref|MutableRefObject)\s*(?=[,\}])",
        "",
        content
    )
    
    # Clean up multiple empty lines
    content = re.sub(r"\n\n\n+", "\n\n", content)
    
    # Remove trailing whitespace from each line
    content = re.sub(r"\s+$", "", content, flags=re.MULTILINE)
    
    return content


def process_files(directory):
    """
    Process all TSX files in a directory and create JSX equivalents
    """
    tsx_files = list(Path(directory).rglob("*.tsx"))
    
    print(f"Found {len(tsx_files)} TSX files")
    
    for tsx_file in tsx_files:
        try:
            # Read the TSX file
            with open(tsx_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Convert to JSX
            jsx_content = convert_tsx_to_jsx(content)
            
            # Create JSX file path
            jsx_file = tsx_file.with_suffix('.jsx')
            
            # Write JSX file
            with open(jsx_file, 'w', encoding='utf-8') as f:
                f.write(jsx_content)
            
            print(f"✓ Converted: {tsx_file.name} -> {jsx_file.name}")
            
        except Exception as e:
            print(f"✗ Error processing {tsx_file.name}: {str(e)}")


if __name__ == "__main__":
    components_dir = r"c:\Users\pruth\New folder\learning-management-system\components"
    process_files(components_dir)
    print("\nConversion complete!")



def process_files(directory):
    """
    Process all TSX files in a directory and create JSX equivalents
    """
    tsx_files = list(Path(directory).rglob("*.tsx"))
    
    print(f"Found {len(tsx_files)} TSX files")
    
    for tsx_file in tsx_files:
        try:
            # Read the TSX file
            with open(tsx_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Convert to JSX
            jsx_content = convert_tsx_to_jsx(content)
            
            # Create JSX file path
            jsx_file = tsx_file.with_suffix('.jsx')
            
            # Write JSX file
            with open(jsx_file, 'w', encoding='utf-8') as f:
                f.write(jsx_content)
            
            print(f"✓ Converted: {tsx_file.name} -> {jsx_file.name}")
            
        except Exception as e:
            print(f"✗ Error processing {tsx_file.name}: {str(e)}")


if __name__ == "__main__":
    components_dir = r"c:\Users\pruth\New folder\learning-management-system\components"
    process_files(components_dir)
    print("\nConversion complete!")
