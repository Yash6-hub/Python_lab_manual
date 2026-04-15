print("\n--- Practical 23: Django Debugging ---")
from django.http import HttpResponse

def home(request):

    # Try block to demonstrate debugging
    try:
        # Intentional error (division by zero)
        a = 10 / 0
        return HttpResponse("<h2>No Error Occurred</h2>")

    except Exception as e:

        # Debug-style output page
        html = f"""
        <html>
        <head>
            <title>Django Debugging Example</title>
        </head>

        <body style="font-family:Arial; text-align:center;">

            <h1 style="color:blue;">Django Debugging Demo</h1>

            <h2 style="color:red;">Error Occurred</h2>

            <p><b>Error Type:</b> {type(e).__name__}</p>
            <p><b>Error Message:</b> {e}</p>

            <hr>

            <h3>Debug Features</h3>
            <ul style="text-align:left; display:inline-block;">
                <li>Shows error type and message</li>
                <li>Helps developers identify issues</li>
                <li>DEBUG = True enables full traceback in terminal</li>
                <li>Useful for troubleshooting exceptions</li>
            </ul>

            <br><br>
            <p><b>Note:</b> Check terminal for full Django traceback.</p>

        </body>
        </html>
        """

        return HttpResponse(html)

