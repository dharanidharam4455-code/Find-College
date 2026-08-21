#!/usr/bin/env python3

# Read the HTML file
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Define the old and new CSS
old_css = '''    .background-section {
      background: linear-gradient(135deg, #e8f4f8 0%, #f0f8fb 100%);
      border-left: 4px solid #1463c3;
      padding: 24px;
      border-radius: 12px;
      margin-bottom: 32px;
      box-shadow: 0 2px 8px rgba(20, 99, 195, 0.08);
    }'''

new_css = '''    .background-section {
      background: linear-gradient(135deg, rgba(232, 244, 248, 0.95) 0%, rgba(240, 248, 251, 0.95) 100%), 
                  url('https://images.unsplash.com/photo-1523806377407-8bd3c3318a25?w=800&q=80') center/cover no-repeat;
      border-left: 4px solid #1463c3;
      padding: 24px;
      border-radius: 12px;
      margin-bottom: 32px;
      box-shadow: 0 2px 8px rgba(20, 99, 195, 0.08);
    }'''

# Replace the CSS
if old_css in content:
    content = content.replace(old_css, new_css)
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Successfully updated background-section CSS with college image')
else:
    print('CSS pattern not found. The file may have been modified differently.')
    # Try to find the pattern anyway
    if '.background-section {' in content:
        print('Found .background-section class, but the exact pattern may be different.')
