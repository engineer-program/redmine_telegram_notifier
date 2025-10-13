mailling_users_list = list()
path_to_file = 'docs/mailling_users.txt'
def read_mailling_users_list():
    with open(path_to_file, 'r') as f:
        mailling_users_list = list(map(lambda x: int(x.strip('\n')), f.readlines()))
    return mailling_users_list

def add_mailling_user_to_list(user_id: int):
    mailling_users_list.append(user_id)
    with open(path_to_file, 'w') as f:
        f.write('\n'.join(map(str, mailling_users_list)))

def delete_mailling_user_from_list(user_id: int):
    if user_id in mailling_users_list:
        mailling_users_list.remove(user_id)
    with open(path_to_file, 'w') as f:
        f.write('\n'.join(map(str, mailling_users_list)))

if __name__ == '__main__':
    mailling_users_list = read_mailling_users_list()
    print(mailling_users_list)
    add_mailling_user_to_list(123)
    print(read_mailling_users_list())
    mailling_users_list = [1, 2, 3]
    add_mailling_user_to_list(125)
    print(read_mailling_users_list())
