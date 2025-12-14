import os
import sys

try:
    from app import create_app
except ImportError as e:
    print(f"Import error: {e}")
    print("Make sure you're running from the project root directory.")
    sys.exit(1)


def main() -> None:
    try:
        # Respect PORT env var when provided; default to Flask's 5000.
        port = int(os.getenv("PORT", 5000))
        print(f"Creating Flask app...")
        app = create_app()
        print(f"Starting server on http://127.0.0.1:{port}")
        print("Press CTRL+C to stop the server")
        app.run(host="127.0.0.1", port=port, debug=True)
    except Exception as e:
        print(f"Error starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()



