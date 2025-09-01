import pickle


def save_file(fname, obj, mode='wb'):
    with open(fname, mode) as file:
        pickle.dump(obj, file)


def load_file(fname, mode='rb'):
    with open(fname, mode) as file:
        return pickle.load(file)

def main():
    pass


if __name__=="__main__":
    main()
    