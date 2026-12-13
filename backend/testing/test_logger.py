import logging
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))


from src.utils.logger import get_logger


class TestGetLogger:
    """Test the logger utility."""

    def test_get_logger_returns_logger(self):
        logger = get_logger('test_logger_1')
        assert isinstance(logger, logging.Logger)

    def test_get_logger_creates_handler(self):
        logger = get_logger('test_logger_handlers')
        assert len(logger.handlers) > 0
        assert any(isinstance(h, logging.StreamHandler) for h in logger.handlers)

    def test_get_logger_no_duplicate_handlers(self):
        logger = get_logger('test_logger_no_dup')
        # Call multiple times, should not add duplicate handlers
        logger2 = get_logger('test_logger_no_dup')
        assert len(logger2.handlers) == len(logger.handlers)

    def test_get_logger_level(self):
        logger = get_logger('test_logger_level_check', log_level=logging.WARNING)
        assert logger.level == logging.WARNING

    def test_logger_outputs_message(self, capsys):  # pyright: ignore[reportUnknownParameterType]
        logger = get_logger('test_logger_output')
        logger.info('test message')
        captured = capsys.readouterr()  # pyright: ignore[reportUnknownMemberType]
        assert 'test message' in captured.out

    def test_logger_name_in_output(self, capsys):  # pyright: ignore[reportUnknownParameterType]
        logger = get_logger('my_test_logger')
        logger.info('hello')
        captured = capsys.readouterr()  # pyright: ignore[reportUnknownMemberType]
        assert 'my_test_logger' in captured.out
