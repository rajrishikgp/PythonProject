"""Assignment 1: Friend of a Friend

Please complete these functions, to answer queries given a dataset of
friendship relations, that meet the specifications of the handout
and docstrings below.

Notes:
- you should create and test your own scenarios to fully test your functions, 
  including testing of "edge cases"
"""

from py_friends.friends import Friends

"""
************** READ THIS ***************
************** READ THIS ***************
************** READ THIS ***************
************** READ THIS ***************
************** READ THIS ***************

If you worked in a group on this project, please type the EIDs of your groupmates below (do not include yourself).
Leave it as TODO otherwise.
Groupmate 1: TODO
Groupmate 2: TODO
"""

def load_pairs(filename):
    """
    Args:
        filename (str): name of input file

    Returns:
        List of pairs, where each pair is a Tuple of two strings

    Notes:
    - Each non-empty line in the input file contains two strings, that
      are separated by one or more space characters.
    - You should remove whitespace characters, and skip over empty input lines.
    """
    list_of_pairs = []
    with open(filename, 'rt') as infile:

# ------------ BEGIN YOUR CODE ------------
        for line in infile:
            if line.strip():
                names = line.strip().split(' ')
                tuple = (names[0], names[1])
                list_of_pairs.append(tuple)


# ------------ END YOUR CODE ------------

    return list_of_pairs 


def make_friends_directory(pairs):
    """Create a directory of persons, for looking up immediate friends

    Args:
        pairs (List[Tuple[str, str]]): list of pairs

    Returns:
        Dict[str, Set] where each key is a person, with value being the set of 
        related persons given in the input list of pairs

    Notes:
    - you should infer from the input that relationships are two-way: 
      if given a pair (x,y), then assume that y is a friend of x, and x is 
      a friend of y
    - no own-relationships: ignore pairs of the form (x, x)
    """
    directory = {}

    # ------------ BEGIN YOUR CODE ------------
    pairs_list = pairs
    x_values = []

    """first break all pairs and append both pair names to a list"""

    for x, y in pairs_list:
        x_values.append(x)
        x_values.append(y)
    """ After list is created, find the unique names"""
    unique_x_values = list(set(x_values))
    """Define empty list"""
    array = []


    """Take each value from the list and go through each pair, if any name matches 
    the value, add the other name to the array"""
    """ Then save the array as key, value pair in a dictionary"""
    for value in unique_x_values:
        for pair1, pair2 in pairs_list:
            if ((value == pair1) and (value != pair2)):
                array.append(pair2)
            elif ((value == pair2) and (value != pair1)):
                array.append(pair1)
        directory[value] = array
        array = []
    """Assign null value to the array after the friends of each value created"""

    
    pass    # implement your code here


    # ------------ END YOUR CODE ------------

    return directory



def find_all_number_of_friends(my_dir):
    """List every person in the directory by the number of friends each has

    Returns a sorted (in decreasing order by number of friends) list 
    of 2-tuples, where each tuples has the person's name as the first element,
    the the number of friends as the second element.
    """
    friends_list = []

    # ------------ BEGIN YOUR CODE ------------
    """Define a dictionary"""
    count_of_values = {}
    for key, value in my_dir.items():
        count_of_values[key] = len(value)

    """A list of tuples as per requirement"""
    list_of_tuples = list(count_of_values.items())

    """Sort the list of tuples; first by descending number of friends and second ascii 
    sort if same number of friends for a tie-break"""
    friends_list = sorted(list_of_tuples, key=lambda x: (-x[1], x[0]))

    pass    # implement your code here

    # ------------ END YOUR CODE ------------

    return friends_list


def make_team_roster(person, my_dir):
    """Returns str encoding of a person's team of friends of friends
    Args:
        person (str): the team leader's name
        my_dir (Dict): dictionary of all relationships

    Returns:
        str of the form 'A_B_D_G' where the underscore '_' is the
        separator character, and the first substring is the 
        team leader's name, i.e. A.  Subsequent unique substrings are 
        friends of A or friends of friends of A, in ASCII order
        and excluding the team leader's name (i.e. A only appears
        as the first substring)

    Notes:
    - Team is drawn from only within two circles of A -- friends of A, plus 
      their immediate friends only
    """
    assert person in my_dir
    label = person

    # ------------ BEGIN YOUR CODE ------------
    frnd_string = ""   """define empty string"""

    """first find nearest friends of label"""

    for key, value in my_dir.items():
        if (key == label):
            frnd_string = my_dir[key]

    """frnd_string is the nearest friends of label"""

    """split the frnd_strng and find the friends for each name in frnd_string"""

    result = []
    frnd2_string = ""  """Define some empty list and string first """

    """To find friends of friends, there are two nested loops one loop iterates over
    the initial friends list and second iterates over my_dir"""

    for part in frnd_string:
        for key, value in my_dir.items():
            if (key == part):
                frnd2_string = my_dir[key]
                result += frnd2_string
            frnd2_string = ""

    """result contains all friends of friends, but we need to add the initial friends """

    result = result + frnd_string

    """find the unique values of all names using set"""
    result = list(set(result))

    """ sort the list by ascii sort"""
    result = sorted(result)

    """ check to see if the label already exists in the list; delete if it exists"""
    if label in result:
        result.remove(label)

    """insert label in the beginning"""
    result.insert(0, label)

    """ joint the list using underscore"""

    reslt_frnd2_string = "_".join(result)

    # ------------ END YOUR CODE ------------

    return (reslt_frnd2_string)


def find_smallest_team(my_dir):
    """Find team with smallest size, and return its roster label str
    - if ties, return the team roster label that is first in ASCII order
    """
    smallest_teams = []

    # ------------ BEGIN YOUR CODE


    pass    # implement your code here

    
    # ------------ END YOUR CODE

    return smallest_teams[0] if smallest_teams else ""



if __name__ == '__main__':
    # To run and examine your function calls

    print('\n1. run load_pairs')
    my_pairs = load_pairs('myfriends.txt')
    print(my_pairs)

    print('\n2. run make_friends_directory')
    my_dir = make_friends_directory(my_pairs)
    print(my_dir) 

    print('\n3. run find_all_number_of_friends')
    print(find_all_number_of_friends(my_dir))

    print('\n4. run make_team_roster')
    my_person = 'DARTHVADER'   # test with this person as team leader
    team_roster = make_team_roster(my_person, my_dir)
    print(team_roster) 

    print('\n5. run find_smallest_team')
    print(find_smallest_team(my_dir))

    print('\n6. run Friends iterator')
    friends_iterator = Friends(my_dir)
    for num, pair in enumerate(friends_iterator):
        print(num, pair)
        if num == 10:
            break
    # since index 0 we read 11 elements
    print(len(list(friends_iterator)) + num + 1)
