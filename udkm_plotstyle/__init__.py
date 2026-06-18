def activate() -> None:
    """Activate the packaged Matplotlib style sheet."""

    from importlib.resources import files

    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    # Register bundled Source Sans 3 fonts
    font_dir = files(__package__) / "fonts"
    for font_file in font_dir.glob("*.ttf"):
        font_manager.fontManager.addfont(str(font_file))

    plt.style.use(files(__package__) / "plotstyle.mplstyle")


__all__ = ["activate"]
