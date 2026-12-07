"""Application factory and development server entrypoint for WasteLess."""

from __future__ import annotations

import os
from pathlib import Path

from flask import Flask

from wasteless.config import DEFAULT_DB_PATH
from wasteless.database import init_db
from wasteless.routes.api import api_bp
from wasteless.routes.pages import pages_bp


def create_app(
    db_path: Path | str | None = None,
    seed: bool = True,
) -> Flask:
    """Create and configure the Flask application instance."""
    root_dir = Path(__file__).resolve().parent
    app = Flask(
        __name__,
        template_folder=str(root_dir / "templates"),
        static_folder=str(root_dir / "static"),
    )

    resolved_db = Path(db_path) if db_path else DEFAULT_DB_PATH
    app.config["DATABASE_PATH"] = resolved_db

    init_db(resolved_db, seed=seed)

    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp)
    return app


app = create_app()


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app.run(host=host, port=port, debug=False)
