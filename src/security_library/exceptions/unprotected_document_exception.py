class UnprotectedDocumentException():
    """Exception raised for when a document is unprotected."""
    
    def __init__(self, message="This document is not protected."):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f'{type(self).__name__}: {self.message}'