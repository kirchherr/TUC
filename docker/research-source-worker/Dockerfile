# syntax=docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e

FROM scratch AS bookworm-security
ADD --checksum=sha256:2cc3411d70739d7f09ee8f1dd145903320294e36bf6bda3cb56dd25eb9a8505f https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam0g_1.5.2-6+deb12u3_amd64.deb /updates/libpam0g.deb
ADD --checksum=sha256:085074025fc11242d320d0aea861f614e075cf80a273024666b950ffe0411f51 https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-modules-bin_1.5.2-6+deb12u3_amd64.deb /updates/libpam-modules-bin.deb
ADD --checksum=sha256:70df6c0f65623896680c3b1199b980fdac9f2274bdfcb24685eca1100644db1d https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-modules_1.5.2-6+deb12u3_amd64.deb /updates/libpam-modules.deb
ADD --checksum=sha256:7781327aaebee1fc215eeb280385385122a424b964169ca48763f26390aba509 https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-runtime_1.5.2-6+deb12u3_all.deb /updates/libpam-runtime.deb
ADD --checksum=sha256:67dc1ee693e5c22b1a2be2bb70d8244b040836ce3f5dd79e006f7806bc3d9f1c https://security.debian.org/debian-security/pool/updates/main/libz/libzstd/libzstd1_1.5.4+dfsg2-5+deb12u1_amd64.deb /updates/libzstd1.deb
ADD --checksum=sha256:ad9f1ea0537a32c9eaecc619563a9db596a5dee33afce8393b1083f22d301e1d https://security.debian.org/debian-security/pool/updates/main/z/zlib/zlib1g_1.2.13.dfsg-1+deb12u1_amd64.deb /updates/zlib1g.deb

FROM python:3.12-slim-bookworm@sha256:0f086103b026048cc50cb5da25ec435c023c5241a83fc44daea593377abc61c4

ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONHASHSEED=0
ENV PYTHONNOUSERSITE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONUTF8=1

RUN --network=none --mount=type=bind,from=bookworm-security,source=/updates,target=/run/tuc-updates \
    export DEBIAN_FRONTEND=noninteractive \
    && dpkg --install /run/tuc-updates/libpam0g.deb /run/tuc-updates/libpam-modules-bin.deb \
    && dpkg --install /run/tuc-updates/libpam-modules.deb /run/tuc-updates/libpam-runtime.deb \
        /run/tuc-updates/libzstd1.deb /run/tuc-updates/zlib1g.deb \
    && python -m pip --isolated --disable-pip-version-check uninstall --yes pip \
    && rm -rf /usr/local/lib/python3.12/ensurepip \
    && groupadd --gid 10001 tuc-worker \
    && useradd --uid 10001 --gid 10001 --no-create-home --shell /usr/sbin/nologin tuc-worker \
    && mkdir -p /opt/tuc/src/tuc/frontend /run/tuc \
    && touch /opt/tuc/src/tuc/__init__.py /opt/tuc/src/tuc/frontend/__init__.py \
    && chown -R 10001:10001 /opt/tuc /run/tuc

COPY --chown=10001:10001 src/ /opt/tuc/src/

USER 10001:10001
WORKDIR /run/tuc

ENTRYPOINT ["python", "-I", "/opt/tuc/src/tuc/frontend/_isolated_source_ingestion_worker.py", "--oci"]
