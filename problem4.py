"""
Problem 4: Data Persistence with JSON
Learn to use Python modules (imports) and save data to files using JSON.
"""

import json
# Note: json is a built-in Python module for working with JSON data


def save_to_json(data, filename):
    """
    Save data to a JSON file.

    Args:
        data: Python data structure (list, dict, etc.)
        filename (str): Name of file to save to

    Returns:
        bool: True if successful, False if error occurred

    Example:
        >>> data = {'name': 'Alice', 'age': 25}
        >>> save_to_json(data, 'test.json')
        True
    """
    # TODO: Implement this function
    # Steps:
    # 1. Open file in write mode
    # 2. Use json.dump() to write data
    # 3. Return True if successful
    # 4. Use try/except to catch errors and return False

    # Hint:
    # with open(filename, 'w') as f:
    #     json.dump(data, f, indent=2)
    try:
        with open(filename, 'w') as f:
            # ouvre le fichier en mode écriture et donne le nom f au fichier
            # mode "w" écrase le fichier s'il existe déjà ou le crée s'il n'existe pas
            json.dump(data, f, indent=2)
            # écrit les données python (donc data) dans le fichier f au format JSON
            # indent=2 pour rendre le fichier plus lisible c tt 
        return True
    except Exception as e:
        #attrape toutes les exceptions (erreurs) qui peuvent survenir
        print(f"Error saving {filename}: {e}")
        return False


def load_from_json(filename):
    """
    Load data from a JSON file.

    Args:
        filename (str): Name of file to load from

    Returns:
        Data from file if successful, None if error occurred

    Example:
        >>> data = load_from_json('test.json')
        >>> data
        {'name': 'Alice', 'age': 25}
    """
    # TODO: Implement this function
    # Steps:
    # 1. Try to open and read the file
    # 2. Use json.load() to parse the data
    # 3. Return the data
    # 4. If file not found or error, return None

    # Hint:
    # with open(filename, 'r') as f:
    #     return json.load(f)
    try:
        with open(filename, 'r') as f:
            # ouvre le fichier en mode lecture et donne le nom f au fichier
            # mode "r" lit le fichier, erreur si le fichier n'existe pas
            return json.load(f)
            # lit les données JSON du fichier f et les convertit en structure python
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return None 


def save_contacts_to_file(contacts, filename="contacts.json"):
    """
    Save a list of contacts to a JSON file.

    Args:
        contacts (list): List of contact dictionaries
        filename (str): File to save to (default: contacts.json)

    Returns:
        bool: True if successful, False otherwise
    """
    # TODO: Implement this function
    # Use save_to_json() to save the contacts list
    return save_to_json(contacts, filename)
    #retourne deja true or false, on l'a crée pour ça


def load_contacts_from_file(filename="contacts.json"):
    """
    Load contacts from a JSON file.

    Args:
        filename (str): File to load from (default: contacts.json)

    Returns:
        list: List of contacts, or empty list if file doesn't exist
    """
    # TODO: Implement this function
    # Use load_from_json() to load contacts
    # If None is returned (file not found), return empty list []
    contacts = load_from_json(filename)
    if contacts is None:
        return []
    return contacts


def append_contact_to_file(contact, filename="contacts.json"):
    """
    Load existing contacts, add a new contact, and save back to file.

    Args:
        contact (dict): Contact dictionary to add
        filename (str): File to use

    Returns:
        bool: True if successful
    """
    # TODO: Implement this function
    # Steps:
    # 1. Load existing contacts
    contacts = load_contacts_from_file(filename)
    # 2. Add new contact to list
    contacts.append(contact)
    # 3. Save updated list back to file
    return save_to_json(contacts, filename)
    # retourne deja true or false, on l'a crée pour ça


def backup_file(source_filename, backup_filename):
    """
    Create a backup copy of a file.

    Args:
        source_filename (str): Original file
        backup_filename (str): Backup file name

    Returns:
        bool: True if successful
    """
    # TODO: Implement this function
    # Load data from source_filename and save to backup_filename
    copy = load_from_json(source_filename)
    return save_to_json(copy, backup_filename)


def get_file_stats(filename):
    """
    Get statistics about a JSON file.

    Args:
        filename (str): File to analyze

    Returns:
        dict or None: Dictionary with keys:
            - 'exists': bool
            - 'type': 'list' or 'dict' or 'other'
            - 'count': number of items (if list) or keys (if dict)
            - 'size_bytes': file size in bytes

    Example:
        >>> get_file_stats('contacts.json')
        {'exists': True, 'type': 'list', 'count': 5, 'size_bytes': 1234}
    """
    # TODO: Implement this function
    # Use os.path.exists() and os.path.getsize() (need to import os)
    # Load the JSON data and determine its type
    import os
    # Check if file exists
    if os.path.exists(filename):
        # Get file size
        size = os.path.getsize(filename)
        # Load data and check type
        data = load_from_json(filename)
        # Return statistics dictionary
        if isinstance(data, list):
            return {'exists': True, 'type': 'list', 'count': len(data), 'size_bytes': size}
        elif isinstance(data, dict):
            return {'exists': True, 'type': 'dict', 'count': len(data.keys()), 'size_bytes': size}
        else:
            return {'exists': True, 'type': 'other', 'count': 0, 'size_bytes': size}
    else:
        return None


def merge_json_files(file1, file2, output_file):
    """
    Merge two JSON files containing lists.

    Args:
        file1 (str): First file
        file2 (str): Second file
        output_file (str): Output file

    Returns:
        bool: True if successful

    Example:
        If file1.json has [1, 2, 3] and file2.json has [4, 5],
        output_file.json will have [1, 2, 3, 4, 5]
    """
    # TODO: Implement this function
    # Steps:
    # 1. Load data from both files
    data1 = load_from_json(file1)
    data2 = load_from_json(file2)
    # 2. If both are lists, combine them
    if data1 is None or data2 is None:
        return False
    if isinstance(data1, list) and isinstance(data2, list):  
    # 3. Save combined list to output_file
        combined_list = data1 + data2
    # 4. Handle cases where files might not exist
        return save_to_json(combined_list, output_file)
    else:  
        return False


def search_json_file(filename, key, value):
    """
    Search a JSON file (containing a list of dicts) for items matching a key-value pair.

    Args:
        filename (str): JSON file to search
        key (str): Key to search for
        value: Value to match

    Returns:
        list: List of matching items

    Example:
        If file has [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
        search_json_file('data.json', 'name', 'Alice')
        returns [{'name': 'Alice', 'age': 25}]
    """
    # TODO: Implement this function
    # Load data and filter items where item[key] == value
    data = load_from_json(filename)
    if data is None or not isinstance(data, list):
        return []
    results = [item for item in data if isinstance(item, dict) and item.get(key) == value]
    return results
    # Fichier JSON contient :
#data = [
    #{'name': 'Alice', 'age': 25},
    #{'name': 'Bob', 'age': 30},
    #{'name': 'Charlie', 'age': 25}
#]


# Test cases
if __name__ == "__main__":
    print("Testing JSON File Operations...")
    print("-" * 50)

    # Test 1: save_to_json and load_from_json
    print("Test 1: save_to_json and load_from_json")
    test_data = {'name': 'Alice', 'age': 25, 'city': 'Paris'}
    save_to_json(test_data, 'test_data.json')
    loaded_data = load_from_json('test_data.json')
    print(f"Saved and loaded: {loaded_data}")
    assert loaded_data == test_data
    print("✓ Passed\n")

    # Test 2: save_contacts_to_file and load_contacts_from_file
    print("Test 2: save and load contacts")
    contacts = [
        {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'},
        {'name': 'Bob', 'phone': '555-0002', 'email': 'bob@email.com'}
    ]
    save_contacts_to_file(contacts, 'test_contacts.json')
    loaded_contacts = load_contacts_from_file('test_contacts.json')
    print(f"Loaded {len(loaded_contacts)} contacts")
    assert len(loaded_contacts) == 2
    assert loaded_contacts[0]['name'] == 'Alice'
    print("✓ Passed\n")

    # Test 3: append_contact_to_file
    print("Test 3: append_contact_to_file")
    new_contact = {'name': 'Charlie', 'phone': '555-0003', 'email': 'charlie@email.com'}
    append_contact_to_file(new_contact, 'test_contacts.json')
    contacts = load_contacts_from_file('test_contacts.json')
    print(f"After append: {len(contacts)} contacts")
    assert len(contacts) == 3
    print("✓ Passed\n")

    # Test 4: backup_file
    print("Test 4: backup_file")
    backup_file('test_contacts.json', 'test_contacts_backup.json')
    backup_data = load_from_json('test_contacts_backup.json')
    print(f"Backup created with {len(backup_data)} items")
    assert len(backup_data) == 3
    print("✓ Passed\n")

    # Test 5: get_file_stats
    print("Test 5: get_file_stats")
    stats = get_file_stats('test_contacts.json')
    print(f"File stats: {stats}")
    assert stats is not None
    assert stats['exists'] == True
    assert stats['type'] == 'list'
    assert stats['count'] == 3
    print("✓ Passed\n")

    # Test 6: merge_json_files
    print("Test 6: merge_json_files")
    list1 = [1, 2, 3]
    list2 = [4, 5, 6]
    save_to_json(list1, 'list1.json')
    save_to_json(list2, 'list2.json')
    merge_json_files('list1.json', 'list2.json', 'merged.json')
    merged = load_from_json('merged.json')
    print(f"Merged list: {merged}")
    assert merged == [1, 2, 3, 4, 5, 6]
    print("✓ Passed\n")

    # Test 7: search_json_file
    print("Test 7: search_json_file")
    results = search_json_file('test_contacts.json', 'name', 'Alice')
    print(f"Search results: {results}")
    assert len(results) == 1
    assert results[0]['name'] == 'Alice'
    print("✓ Passed\n")

    # Cleanup
    print("Cleaning up test files...")
    import os
    for file in ['test_data.json', 'test_contacts.json', 'test_contacts_backup.json',
                 'list1.json', 'list2.json', 'merged.json']:
        if os.path.exists(file):
            os.remove(file)
    print("✓ Cleaned up\n")

    print("=" * 50)
    print("All tests passed! You've mastered JSON file operations!")
