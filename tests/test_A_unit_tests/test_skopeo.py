from pathlib import Path
from tempfile import TemporaryDirectory

from cipug.resolver import Image_Version_Resolver
from cipug.utils import check_dependencies
from tests.mock_tools import Skopeo as SkopeoMock
from tests.mock_tools.environment import Environment, LogEntry


def test_skopeo_tool_with_arguments():
    # "env skopeo" stands in for a command with arguments like "docker run --rm quay.io/skopeo/stable"
    tmp_ctx = TemporaryDirectory()
    tmp_path = Path(tmp_ctx.name)

    with Environment(
        tools = [SkopeoMock],
        env_overwrites = {
            "CIPUG_SKOPEO_TOOL": "env skopeo",
            "CIPUG_SERVICE_STOP_START": "false",  # No compose tool needed
            "CIPUG_CACHE_LOCATION": str(tmp_path / "cipug_test_cache.json"),
            "CIPUG_SERVICES_ROOT": str(tmp_path),  # Not needed for the test, but Config() checks for it
        },
        tmp_ctx = tmp_ctx  # reuse the temporary directory for the environment
    ) as e:
        check_dependencies()
        assert e.log == []  # Only "env" is looked for, skopeo doesn't need to be installed

        image_tagged = "ghcr.io/immich-app/immich-server:release"
        assert Image_Version_Resolver().resolve_image_version(image_tagged).startswith(
            "ghcr.io/immich-app/immich-server@sha256:"
        )
        assert [entry.cmdline for entry in e.log] == [
            ["skopeo", "inspect", "--no-tags", f"docker://{image_tagged}"]
        ]


def test_skopeo():
    # We want to work with a controlled test cache. Therefore we create
    # a temporary directory with our cache in it.
    tmp_ctx = TemporaryDirectory()
    tmp_path = Path(tmp_ctx.name)
    test_cache = tmp_path / "cipug_test_cache.json"

    with Environment(
        tools = [SkopeoMock],
        env_overwrites = {
            "CIPUG_CACHE_LOCATION": str(test_cache.resolve()),
            "CIPUG_CACHE_DURATION": str(3600),
            "CIPUG_SERVICES_ROOT": str(tmp_path),  # Not needed for the test, but Config() checks for it
        },
        tmp_ctx = tmp_ctx  # reuse the temporary directory for the environment
    ) as e:
        resolver = Image_Version_Resolver()
        assert not test_cache.is_file()  # Cache file doesn't exist yet
        image_tagged = "ghcr.io/immich-app/immich-server:release"
        image_hashed = resolver.resolve_image_version(image_tagged)
        assert image_hashed == (
            "ghcr.io/immich-app/immich-server@sha256:"
            "72a9b9de6c6abfa7a9c9cdc244ae4d2bd9fea2ae00997f194cbd10aca72ea210"
        )
        assert test_cache.is_file()  # Cache file exists now

        # We expect one successful call to the mock skopeo binary
        log: list[LogEntry] = e.log
        assert len(log) == 1
        entry = log[0]
        assert entry.name == "skopeo"
        assert entry.action.returncode == 0

        # Resolve the same image tag again. Our test_cache should be used
        # now and we expect no additional call to skopeo (the number of calls
        # stays 1 from above)
        image_hashed = resolver.resolve_image_version(image_tagged)
        assert image_hashed == (
            "ghcr.io/immich-app/immich-server@sha256:"
            "72a9b9de6c6abfa7a9c9cdc244ae4d2bd9fea2ae00997f194cbd10aca72ea210"
        )
        assert len(e.log) == 1

        # Test loading the cache from disk
        resolver2 = Image_Version_Resolver()
        assert sorted(resolver.cache.keys()) == sorted(resolver2.cache.keys())
        for key, entry_1 in resolver.cache.items():
            entry_2 = resolver2.cache[key]
            assert entry_1.time == entry_2.time
            assert entry_1.result == entry_2.result
