import argparse

def get_file_count(folder):
    """Get number of files in incremental Volume path.
    
    Returns:
        int: Number of files in the path
    """
    path = f"/Volumes/project/landing/raw/incremental/child/{folder}/"
    
    try:
        files = dbutils.fs.ls(path)
        file_count = sum(1 for f in files if not f.isDir())
        
        # Set task value so downstream tasks can access it
        # Access in downstream tasks with: {{tasks.task_name.values.file_count}}
        dbutils.jobs.taskValues.set(key="file_count", value=file_count)
        
        print(f"Files found in orders: {file_count}")
        return file_count
    except Exception as e:
        print(f"Error: {e}")
        dbutils.jobs.taskValues.set(key="file_count", value=0)
        return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", default="customers")
    args = parser.parse_args()
    
    get_file_count(args.folder)
