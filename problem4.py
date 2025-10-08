"""
Problem 4: Data Persistence with JSON
Learn to use Python modules (imports) and save data to files using JSON.
"""

import json
import os
# Note: json is a built-in Python module for working with JSON data
# pylint: disable=redefined-outer-name

def save_to_json(data, filename):
    """
    Save data to a JSON file.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        print(f"✅ Data saved to '{filename}'")
        return True
    except Exception as e:  # pylint: disable=broad-exception-caught
        print(f"❌ Error saving to '{filename}': {e}")
        return False


def load_from_json(filename):
    """
    Load data from a JSON file.
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"✅ Data loaded successfully from '{filename}'")
        return data
    except FileNotFoundError:
        print(f"⚠️ File '{filename}' not found.")
        return None
    except json.JSONDecodeError:
        print(f"❌ Error: '{filename}' is not a valid JSON file.")
        return None
    except Exception as e:  #pylint: disable=broad-exception-caught
        print(f"❌ Unexpected error loading '{filename}': {e}")
        return None


def save_contacts_to_file(contacts, filename="contacts.json"):
    """
    Save a list of contacts to a JSON file.
    """
    success = save_to_json(contacts, filename)
    if success:
        print(f"✅ Contacts successfully saved to '{filename}'")
        return True
    else:
        print(f"❌ Failed to save contacts to '{filename}'")
        return False


def load_contacts_from_file(filename="contacts.json"):
    """
    Load contacts from a JSON file.
    """
    data = load_from_json(filename)

    if data is None:
        print("⚠️ No contacts loaded. Returning an empty list.")
        return []

    print(f"✅ Contacts successfully loaded from '{filename}'")
    return data



def append_contact_to_file(contact, filename="contacts.json"):
    """
    Load existing contacts, add a new contact, and save back to file.
    """
    # Step 1: Load existing contacts
    contacts = load_contacts_from_file(filename)

    # Step 2: Add the new contact to the list
    contacts.append(contact)

    # Step 3: Save updated list back to file
    success = save_contacts_to_file(contacts, filename)

    if success:
        print(f"✅ Contact '{contact['name']}' added and saved to '{filename}'")
        return True
    else:
        print(f"❌ Failed to save updated contacts to '{filename}'")
        return False



def backup_file(source_filename, backup_filename):
    """
    Create a backup copy of a file.
    """
    # Step 1: Load data from the source file
    data = load_from_json(source_filename)

    if data is None:
        print(f"⚠️ Could not read '{source_filename}'. Backup not created.")
        return False

    # Step 2: Save data to the backup file
    success = save_to_json(data, backup_filename)

    if success:
        print(f"✅ Backup created successfully: '{backup_filename}'")
        return True
    else:
        print(f"❌ Failed to save backup file '{backup_filename}'")
        return False


def get_file_stats(filename):
    """
    Get statistics about a JSON file.
    """
    stats = {
        "exists": False,
        "type": None,
        "count": 0,
        "size_bytes": 0
    }

    # Step 1: Check if file exists
    if not os.path.exists(filename):
        print(f"⚠️ File '{filename}' does not exist.")
        return stats

    stats["exists"] = True
    stats["size_bytes"] = os.path.getsize(filename)

    # Step 2: Try to load JSON data
    data = load_from_json(filename)

    if data is None:
        stats["type"] = "other"
        return stats

    # Step 3: Identify data type and count
    if isinstance(data, list):
        stats["type"] = "list"
        stats["count"] = len(data)
    elif isinstance(data, dict):
        stats["type"] = "dict"
        stats["count"] = len(data.keys())
    else:
        stats["type"] = "other"

    return stats



def merge_json_files(file1, file2, output_file):
    """
    Merge two JSON files containing lists.
    """
    # Step 1: Load data from both files
    data1 = load_from_json(file1)
    data2 = load_from_json(file2)

    # Step 2: Handle missing or invalid files
    if data1 is None:
        print(f"⚠️ File '{file1}' not found or invalid. Using empty list.")
        data1 = []
    if data2 is None:
        print(f"⚠️ File '{file2}' not found or invalid. Using empty list.")
        data2 = []

    # Step 3: Check that both are lists
    if not isinstance(data1, list) or not isinstance(data2, list):
        print("❌ Both files must contain JSON lists.")
        return False

    # Step 4: Merge lists
    merged = data1 + data2

    # Step 5: Save combined data to output_file
    success = save_to_json(merged, output_file)

    if success:
        print(f"✅ Merged {len(data1)} + {len(data2)} items into '{output_file}'")
        return True
    else:
        print(f"❌ Failed to save merged file '{output_file}'")
        return False



def search_json_file(filename, key, value):
    """
    Search a JSON file (containing a list of dicts) for items matching a key-value pair.
    """
    # Step 1: Load data
    data = load_from_json(filename)

    if data is None:
        print(f"⚠️ File '{filename}' not found or invalid.")
        return []

    # Step 2: Ensure data is a list
    if not isinstance(data, list):
        print(f"❌ File '{filename}' does not contain a list of items.")
        return []

    # Step 3: Filter matches
    matches = [item for item in data if isinstance(item, dict) and item.get(key) == value]

    # Step 4: Display results
    if matches:
        print(f"✅ Found {len(matches)} item(s) where '{key}' == '{value}'")
    else:
        print(f"⚠️ No items found where '{key}' == '{value}'")

    return matches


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
    assert stats['exists'] == True #pylint: disable=singleton-comparison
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

    for file in ['test_data.json', 'test_contacts.json', 'test_contacts_backup.json',
                 'list1.json', 'list2.json', 'merged.json']:
        if os.path.exists(file):
            os.remove(file)
    print("✓ Cleaned up\n")

    print("=" * 50)
    print("All tests passed! You've mastered JSON file operations!")
