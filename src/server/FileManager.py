from pathlib import Path
from contextlib import closing
import sqlite3, os, sys

src_path = Path(__file__).resolve().parent
resource_path = lambda relative_path :\
    os.path.join(
        sys._MEIPASS if hasattr(sys, "_MEIPASS")\
            else src_path,
        relative_path
    )

# Paths
database_path = resource_path("_database.db")