"""
Problem 2: Dictionary Operations and Nested Structures
Practice working with Python dictionaries - creating, accessing, modifying, and nesting them.
"""

import string
def create_student_record(name, age, major, gpa):
    """
    Create a student record as a dictionary.

    Args:
        name (str): Student name
        age (int): Student age
        major (str): Student major
        gpa (float): Student GPA

    Returns:
        dict: Student record with keys 'name', 'age', 'major', 'gpa'

    Example:
        >>> create_student_record("Alice", 20, "Computer Science", 3.8)
        {'name': 'Alice', 'age': 20, 'major': 'Computer Science', 'gpa': 3.8}
    """
    # TODO: Implement this function
    student_record = {
        "name": name,
        "age": age,
        "major": major,
        "gpa": gpa
    }
    return student_record
    # Return a dictionary with the provided information


def get_value_safely(dictionary, key, default=None):
    """
    Get a value from a dictionary safely, returning default if key doesn't exist.

    Args:
        dictionary (dict): The dictionary to search
        key: The key to look for
        default: Value to return if key not found

    Returns:
        The value if key exists, otherwise default

    Example:
        >>> d = {'a': 1, 'b': 2}
        >>> get_value_safely(d, 'a')
        1
        >>> get_value_safely(d, 'c', 'Not found')
        'Not found'
    """
    # TODO: Implement this function
    # Hint: Use the .get() method or check if key in dictionary
    return dictionary.get(key, default)
    # on doit rentrer le paramètre default dans get
    # car sinon on ignore le paramètre default


def merge_dictionaries(dict1, dict2):
    """
    Merge two dictionaries. If keys conflict, dict2's values take precedence.

    Args:
        dict1 (dict): First dictionary
        dict2 (dict): Second dictionary

    Returns:
        dict: Merged dictionary

    Example:
        >>> merge_dictionaries({'a': 1, 'b': 2}, {'b': 3, 'c': 4})
        {'a': 1, 'b': 3, 'c': 4}
    """
    # TODO: Implement this function
    # Create a new dictionary with items from both
    merged = {}  # On crée un nouveau dictionnaire vide
    # D'abord on copie tout dict1
    for key in dict1:
        merged[key] = dict1[key]
    # Ensuite on copie tout dict2 (qui écrase les valeurs de dict1 si c la même clé)
    for key in dict2:
        merged[key] = dict2[key]
    # On pourrait aussi faire merged = dict1.copy() puis merged.update(dict2)
    # ça copie dict1 puis met à jour avec dict2 en ecrasant les valeurs en cas de conflit
    return merged


def count_word_frequency(text):
    """
    Count the frequency of each word in a text string.
    Convert to lowercase and ignore punctuation.

    Args:
        text (str): Input text

    Returns:
        dict: Dictionary mapping each word to its frequency

    Example:
        >>> count_word_frequency("hello world hello")
        {'hello': 2, 'world': 1}
    """
    # TODO: Implement this function
    # Steps:
    # 1. Convert text to lowercase
    # 2. Remove punctuation (you can use .replace() or import string)
    # 3. Split into words
    # 4. Count each word's frequency
    
    frequency = {}
    text = text.lower()
    translator = str.maketrans('', '', string.punctuation)
    cleaned_text = text.translate(translator)
    words = cleaned_text.split() #ça nous donne une liste et separe le texte par les espaces
    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1
    return frequency


def invert_dictionary(dictionary):
    """
    Invert a dictionary (swap keys and values).
    Assume all values are unique.

    Args:
        dictionary (dict): Dictionary to invert

    Returns:
        dict: Inverted dictionary

    Example:
        >>> invert_dictionary({'a': 1, 'b': 2, 'c': 3})
        {1: 'a', 2: 'b', 3: 'c'}
    """
    # TODO: Implement this function
    # Create a new dictionary with values as keys and keys as values
    inverted = {}
    for key, value in dictionary.items():
        inverted[value] = key
    return inverted


def filter_dictionary(dictionary, keys_to_keep):
    """
    Create a new dictionary with only the specified keys.

    Args:
        dictionary (dict): Source dictionary
        keys_to_keep (list): List of keys to keep

    Returns:
        dict: Filtered dictionary

    Example:
        >>> filter_dictionary({'a': 1, 'b': 2, 'c': 3, 'd': 4}, ['a', 'c'])
        {'a': 1, 'c': 3}
    """
    # TODO: Implement this function
    # Loop through keys_to_keep and add them to result if they exist
    filtered = {}
    for key in keys_to_keep:
        if key in dictionary.keys():
            # ou in dictionary tout court ça cherche dans les clés par défaut
            filtered[key] = dictionary[key]
    return filtered


def group_by_first_letter(words):
    """
    Group words by their first letter.

    Args:
        words (list): List of words

    Returns:
        dict: Dictionary where keys are first letters, values are lists of words

    Example:
        >>> group_by_first_letter(['apple', 'banana', 'apricot', 'blueberry'])
        {'a': ['apple', 'apricot'], 'b': ['banana', 'blueberry']}
    """
    # TODO: Implement this function
    # For each word:
    #   - Get first letter
    #   - Add word to the list for that letter
    # Hint: Use .setdefault() or check if key exists
    grouped = {}
    for word in words:
        first_letter = word[0].lower()
        # setdefault crée la liste vide si nécessaire et ajoute le mot dedans
        # si elle existe déjà, ajoute juste le mot dedans
        grouped.setdefault(first_letter, [])
        grouped[first_letter].append(word)
    return grouped

def calculate_grades_average(students):
    """
    Calculate the average grade for each student.

    Args:
        students (dict): Dictionary where keys are student names,
                        values are lists of grades

    Returns:
        dict: Dictionary where keys are student names,
              values are average grades (rounded to 2 decimals)

    Example:
        >>> calculate_grades_average({
        ...     'Alice': [90, 85, 88],
        ...     'Bob': [75, 80, 78]
        ... })
        {'Alice': 87.67, 'Bob': 77.67}
    """
    # TODO: Implement this function
    # For each student, calculate average of their grades
    # Hint: sum(grades) / len(grades)
    averages = {}
    for student, grades in students.items():
        averages[student] = round(sum(grades) / len(grades), 2)
    return averages


def nested_dict_access(data, keys):
    """
    Access a nested dictionary using a list of keys.
    Return None if any key doesn't exist.

    Args:
        data (dict): Nested dictionary
        keys (list): List of keys to traverse

    Returns:
        Value at the nested location, or None if not found

    Example:
        >>> data = {'a': {'b': {'c': 123}}}
        >>> nested_dict_access(data, ['a', 'b', 'c'])
        123
        >>> nested_dict_access(data, ['a', 'x'])
        None
    """
    # TODO: Implement this function
    # Start with data, then traverse using each key
    # Return None if any key is missing
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return None
    return current
    data = {'a': {'b': {'c': 123}}}
keys = ['a', 'b', 'c']

# Itération 1: key = 'a'
#current = data  # c'est un dict ✓
#'a' in current  # True ✓
#current = current['a']  # current = {'b': {'c': 123}}
# Itération 2: key = 'b'
#current = {'b': {'c': 123}}  # c'est un dict ✓
#'b' in current  # True ✓
#current = current['b']  # current = {'c': 123}
# Itération 3: key = 'c'
#current = {'c': 123}  # c'est un dict ✓
#'c' in current  # True ✓
#scurrent = current['c']  # current = 123 (plus un dict!)

# Itération 1: key = 'a'
#current = current['a']     Permet de descendre dans le dictionnaire
# current était {'a': {'b': {'c': 123}}}
# current devient {'b': {'c': 123}}
# Itération 2: key = 'b'
#current = current['b']
# current était {'b': {'c': 123}}
# current devient {'c': 123}
# Itération 3: key = 'c'
#current = current['c']
# current était {'c': 123}
# current devient 123


# Test cases
if __name__ == "__main__":
    print("Testing Dictionary Operations...")
    print("-" * 50)

    # Test create_student_record
    print("Test 1: create_student_record")
    result = create_student_record("Alice", 20, "CS", 3.8)
    print(f"Result: {result}")
    assert result == {'name': 'Alice', 'age': 20, 'major': 'CS', 'gpa': 3.8}
    print("✓ Passed\n")

    # Test get_value_safely
    print("Test 2: get_value_safely")
    d = {'a': 1, 'b': 2}
    assert get_value_safely(d, 'a') == 1
    assert get_value_safely(d, 'c', 'Not found') == 'Not found'
    print("✓ Passed\n")

    # Test merge_dictionaries
    print("Test 3: merge_dictionaries")
    result = merge_dictionaries({'a': 1, 'b': 2}, {'b': 3, 'c': 4})
    print(f"Result: {result}")
    assert result == {'a': 1, 'b': 3, 'c': 4}
    print("✓ Passed\n")

    # Test count_word_frequency
    print("Test 4: count_word_frequency")
    result = count_word_frequency("hello world hello")
    print(f"Result: {result}")
    assert result == {'hello': 2, 'world': 1}
    print("✓ Passed\n")

    # Test invert_dictionary
    print("Test 5: invert_dictionary")
    result = invert_dictionary({'a': 1, 'b': 2, 'c': 3})
    print(f"Result: {result}")
    assert result == {1: 'a', 2: 'b', 3: 'c'}
    print("✓ Passed\n")

    # Test filter_dictionary
    print("Test 6: filter_dictionary")
    result = filter_dictionary({'a': 1, 'b': 2, 'c': 3, 'd': 4}, ['a', 'c'])
    print(f"Result: {result}")
    assert result == {'a': 1, 'c': 3}
    print("✓ Passed\n")

    # Test group_by_first_letter
    print("Test 7: group_by_first_letter")
    result = group_by_first_letter(['apple', 'banana', 'apricot', 'blueberry'])
    print(f"Result: {result}")
    assert result == {'a': ['apple', 'apricot'], 'b': ['banana', 'blueberry']}
    print("✓ Passed\n")

    # Test calculate_grades_average
    print("Test 8: calculate_grades_average")
    result = calculate_grades_average({
        'Alice': [90, 85, 88],
        'Bob': [75, 80, 78]
    })
    print(f"Result: {result}")
    assert result == {'Alice': 87.67, 'Bob': 77.67}
    print("✓ Passed\n")

    # Test nested_dict_access
    print("Test 9: nested_dict_access")
    data = {'a': {'b': {'c': 123}}}
    assert nested_dict_access(data, ['a', 'b', 'c']) == 123
    assert nested_dict_access(data, ['a', 'x']) is None
    print("✓ Passed\n")

    print("=" * 50)
    print("All tests passed! Excellent work!")
