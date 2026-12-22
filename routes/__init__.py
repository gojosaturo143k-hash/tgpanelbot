"""Registers every Web Panel API blueprint on the Flask app."""

import logging

log = logging.getLogger(__name__)


def register_blueprints(app):
    from routes.chats import bp as chats_bp
    from routes.dashboard import bp as dashboard_bp
    from routes.dms import bp as dms_bp
    from routes.groups import bp as groups_bp
    from routes.media import bp as media_bp
    from routes.status import bp as status_bp
    from routes.stickers import bp as stickers_bp

    for blueprint in (
        groups_bp,
        dms_bp,
        dashboard_bp,
        status_bp,
        chats_bp,
        # The media proxy serves the signed voice/sticker file URLs that
        # message payloads embed (/api/media/<file_id>). Without it every
        # voice note and sticker image in the panel fails with 404 —
        # this registration was missing, which is why voice notes sent by
        # users could not be played.
        media_bp,
        # Serves GET /api/stickers/recent for the panel's sticker picker.
        stickers_bp,
    ):
        app.register_blueprint(blueprint)

    log.info(
        "Registered Web Panel blueprints: groups, dms, dashboard, status, "
        "chats, media, stickers"
    )
