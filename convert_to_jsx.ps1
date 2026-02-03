# PowerShell script to convert TSX files to JSX
# This script removes TypeScript type annotations while preserving functionality

param(
    [string]$SourcePath = "c:\Users\pruth\New folder\learning-management-system\components"
)

# Get all TSX files
$tsxFiles = Get-ChildItem -Path $SourcePath -Filter "*.tsx" -Recurse

Write-Host "Found $($tsxFiles.Count) TSX files to convert"

foreach ($file in $tsxFiles) {
    $content = Get-Content -Path $file.FullName -Raw
    
    # Remove TypeScript imports and replace with React
    $content = $content -replace 'import.*?from [''"]react[''"]', "import React from 'react'"
    
    # Remove interface/type definitions (keep the declaration but remove type annotations)
    # This is a basic conversion - more complex types need manual handling
    $content = $content -replace '\binterface\s+\w+\s*\{[^}]*\}', ''
    $content = $content -replace '\btype\s+\w+\s*=\s*\{[^}]*\}', ''
    
    # Remove React.ReactNode and replace with ReactNode or keep as is for children
    $content = $content -replace 'React\.ReactNode', 'any'
    $content = $content -replace '\breact\.ReactNode\b', 'any'
    
    # Remove type definitions from function parameters
    # This is complex, so we'll do it in a more targeted way
    
    # Remove trailing type annotations
    $content = $content -replace ':\s*\w+\s*<[^>]*>', ''
    $content = $content -replace ':\s*(string|number|boolean|any|void|object)\s*(?=[,\)])', ''
    $content = $content -replace ':\s*(React\.)?FC<[^>]*>', ''
    $content = $content -replace ':\s*\([^)]*\)\s*=>', ''
    
    # Save as JSX
    $jsxPath = $file.FullName -replace '\.tsx$', '.jsx'
    Set-Content -Path $jsxPath -Value $content
    
    Write-Host "Converted: $($file.Name) -> $([System.IO.Path]::GetFileName($jsxPath))"
}

Write-Host "Conversion complete!"
