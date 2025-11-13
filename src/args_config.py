from pathlib import Path

def make_args_config(config_parser):
    """
    Make argumnents for the configuration mode.
    """
    config_parser.add_argument("--path", type=str, default=Path(__file__).parent.parent / "chatent.config", help="Path to the configuration file, default value: current directory.")