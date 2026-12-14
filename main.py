
from services.library_manager import LibraryManager
from Interface.app import create_app


# Create library manager
library = LibraryManager("My Library")

# Create interface
app = create_app(library)

# Launch application
app.launch()
