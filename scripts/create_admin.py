
from getpass import getpass

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from backend.app.core.database import SessionLocal
from backend.app.core.security import hash_password
from backend.app.models import User


def main():
    print("\n===== CIVICSENSE ADMIN PROVISIONING =====")

    full_name = input("Admin full name: ").strip()
    email = input("Admin email: ").strip().lower()

    if not full_name or len(full_name) > 100:
        raise SystemExit("Invalid full name.")

    if not email or len(email) > 150 or "@" not in email:
        raise SystemExit("Invalid email address.")

    password = getpass("Create admin password: ")
    confirmation = getpass("Confirm admin password: ")

    if password != confirmation:
        raise SystemExit("Passwords do not match.")

    if len(password) < 12 or len(password) > 128:
        raise SystemExit(
            "Password must contain between 12 and 128 characters."
        )

    db = SessionLocal()

    try:
        existing_user = db.scalar(
            select(User).where(User.email == email)
        )

        if existing_user:
            raise SystemExit(
                "This email already exists. No account was changed. "
                "Use a separate, unused admin email."
            )

        admin = User(
            full_name=full_name,
            email=email,
            password_hash=hash_password(password),
            role="admin",
        )

        db.add(admin)
        db.commit()

        print("\nADMIN ACCOUNT CREATED SUCCESSFULLY!")
        print("Administrator role: VERIFIED")

    except IntegrityError:
        db.rollback()
        raise SystemExit(
            "Account creation failed because the email already exists."
        )

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
