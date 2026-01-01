import os
import datetime

def write_to_html_file(content: str) -> str:
    """
    Saves the provided content (HTML, CSS, JS) to an HTML file in the outputs directory.
    The filename is generated based on the file count and current timestamp.

    Args:
        content (str): The HTML content to save.

    Returns:
        str: Maximally descriptive message about where the file was saved.
    """
    try:
        # Define outputs directory in the workspace
        # Assuming we are running from the root of the workspace or relative to it
        # We need to find the outputs directory. Based on d:\Mukunthan\google-adk-learing\outputs
        # We can try to locate it relative to this file or just use absolute path logic if needed
        # But safest is relative to CWD if CWD is project root.
        # Let's try to construct it relative to this file's location to be safe.
        
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        output_dir = os.path.join(base_dir, 'outputs')
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Count existing files
        # We only count files, not directories
        files = [f for f in os.listdir(output_dir) if os.path.isfile(os.path.join(output_dir, f))]
        file_count = len(files) + 1 # Use current count + 1 for the new file identifier

        # Get current date and time
        now = datetime.datetime.now()
        # Format: filE_{count}_{day}_{month}_{year}_{hour}_{minute}.html
        # User example: filE_1_01_01_2026_4_20.html
        date_time_str = now.strftime("%d_%m_%Y_%H_%M")
        
        filename = f"filE_{file_count}_{date_time_str}.html"
        file_path = os.path.join(output_dir, filename)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return f"Successfully saved content to {file_path}"

    except Exception as e:
        return f"Error saving file: {str(e)}"
