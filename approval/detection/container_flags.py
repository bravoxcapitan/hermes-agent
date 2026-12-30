"""The ``--rm`` of ``docker run --rm ...`` is not an ``rm`` command (#132313).

The delete rules match ``rm`` as a bare word anywhere in the line, so ``--rm --network=none`` read as a
recursive delete and ``--rm -v /srv:/x`` as a delete in the root path. A real ``rm`` in the line, in the
container's own command too, is a word of its own and still matches.
"""

import re

_RM_FLAG_RE = re.compile(r"(?<=\s)--rm(?=\s|$)")
# Those rules also stopped containers that get the host itself, and no other rule does: the whole disk,
# the Docker socket or full privileges keep the prompt.
_HOST_ACCESS_RE = re.compile(r"""--privileged\b|docker\.sock\b|[\s="'v]/+[:,]""")


def drop_rm_flag(command: str) -> str:
    """Lowercased *command* without its ``--rm`` flags, unless a container in it gets host access."""
    if "--rm" not in command or _HOST_ACCESS_RE.search(command):
        return command
    return _RM_FLAG_RE.sub("", command)
