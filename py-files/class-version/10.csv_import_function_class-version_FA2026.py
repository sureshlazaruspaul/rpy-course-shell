# file: csv_import.py
# add emoticons to logging messages for quick diagnosis
# Example usage: success: ✅, warning: ⚠️, error: ❌

import pandas as pd
from pathlib import Path
import logging
from typing import Union, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# abs_path = Path("C:\\data\\iris.csv")
# if abs_path.exists():
#     print("File exists.")
# df = pd.read_csv(abs_path)

def import_csv(
        filepath: Union[str, Path]
        ) -> Optional[tuple[bool, pd.DataFrame]]:
    "If the import was a success: True, df"
    "If the import was a failure: False, empty df"

    # is filepath valid? 

    # filepath is empty
    if filepath is None:
        logger.info("❌ filepath is empty. Specify a correct filepath.")
        return None

    # not a string or a Path object
    if not isinstance(filepath, str) and not isinstance(filepath, Path):
        logger.info("❌ filepath is not a string or a Path object. Specify a correct filepath.")
        return None

    # if filepath a string, convert it to Path object

    if isinstance(filepath, str):
        logger.info("✅ Converting str path to a Path object.")
        filepath = Path(filepath)

    # does file exist?

    if not filepath.exists():
        logger.info(f"❌ file does not exists in {filepath}. Specify a correct filepath.")
        return None

    # if filepath does not point to a csv file

    if filepath.suffix.lower() != ".csv":
        logger.info("❌ file not a csv file.")
        return None


    # if imported dataframe is valid? empty?

    imported_df: pd.DataFrame = pd.read_csv(filepath)

    # check if imported dataframe is valid

    if imported_df.empty or not isinstance(imported_df, pd.DataFrame):
        logger.info("❌ path and file exists, import resulted in an empty df.")
        return False, pd.DataFrame()

    logger.info("✅ Import successful.")

    return True, imported_df


# Function Usage:

if import_csv(filepath = Path("C:\data\mtcars2.csv")) is not None:
    was_import_sucessful, df = import_csv(filepath = Path("C:\data\mtcars2.csv"))

    if was_import_sucessful:
        logger.info(
            df.head()
        )
    else:
        print("❌ import failed.")
        logger.info(f"Import status: {was_import_sucessful}")
else:
    print("❌ User error.")

