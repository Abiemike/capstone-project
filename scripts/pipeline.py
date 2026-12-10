import time

from store import store
from clean import clean
from enrich import enrich
from validate import validate
from load import load

def main():

    start = time.time()

    store()
    clean()
    enrich()
    validate()
    load()

    print(
        f"Pipeline completed in "
        f"{time.time()-start:.2f} seconds"
    )

if __name__ == "__main__":
    main()