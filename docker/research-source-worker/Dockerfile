# syntax=docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e

FROM scratch AS bookworm-security
ADD --checksum=sha256:2cc3411d70739d7f09ee8f1dd145903320294e36bf6bda3cb56dd25eb9a8505f https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam0g_1.5.2-6+deb12u3_amd64.deb /updates/libpam0g.deb
ADD --checksum=sha256:085074025fc11242d320d0aea861f614e075cf80a273024666b950ffe0411f51 https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-modules-bin_1.5.2-6+deb12u3_amd64.deb /updates/libpam-modules-bin.deb
ADD --checksum=sha256:70df6c0f65623896680c3b1199b980fdac9f2274bdfcb24685eca1100644db1d https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-modules_1.5.2-6+deb12u3_amd64.deb /updates/libpam-modules.deb
ADD --checksum=sha256:7781327aaebee1fc215eeb280385385122a424b964169ca48763f26390aba509 https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-runtime_1.5.2-6+deb12u3_all.deb /updates/libpam-runtime.deb
ADD --checksum=sha256:67dc1ee693e5c22b1a2be2bb70d8244b040836ce3f5dd79e006f7806bc3d9f1c https://security.debian.org/debian-security/pool/updates/main/libz/libzstd/libzstd1_1.5.4+dfsg2-5+deb12u1_amd64.deb /updates/libzstd1.deb
ADD --checksum=sha256:ad9f1ea0537a32c9eaecc619563a9db596a5dee33afce8393b1083f22d301e1d https://security.debian.org/debian-security/pool/updates/main/z/zlib/zlib1g_1.2.13.dfsg-1+deb12u1_amd64.deb /updates/zlib1g.deb
ADD --checksum=sha256:292f3899f35d62b04d97a519d099ed474bcf8208b4c2a367a80ed577810c2064 https://security.debian.org/debian-security/pool/updates/main/g/glibc/libc6_2.36-9+deb12u15_amd64.deb /updates/libc6.deb
ADD --checksum=sha256:3459e7cff90df2252857d38839cd19260b770e92dacca5696a8be4833a726a5f https://security.debian.org/debian-security/pool/updates/main/g/glibc/libc-bin_2.36-9+deb12u15_amd64.deb /updates/libc-bin.deb
ADD --checksum=sha256:2bb15378c26a9f49594838ce8cfa060716db686ad5c2f19948544885d4c1e4f0 https://security.debian.org/debian-security/pool/updates/main/u/util-linux/bsdutils_2.38.1-5+deb12u4_amd64.deb /updates/bsdutils.deb
ADD --checksum=sha256:20d0e4391f05a7223e446cc119ef32d5c94c8de0428ce670f46596bf21f7cc32 https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libblkid1_2.38.1-5+deb12u4_amd64.deb /updates/libblkid1.deb
ADD --checksum=sha256:95d66e64efcc91e3fb727d566e6e2c5d4eff03384bf9d18ccd64b21488e4d0cb https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libmount1_2.38.1-5+deb12u4_amd64.deb /updates/libmount1.deb
ADD --checksum=sha256:ddfca769625cfe74ff5f5ee7382caba0c9818e5a207b8cf36f6a242b537a806e https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libsmartcols1_2.38.1-5+deb12u4_amd64.deb /updates/libsmartcols1.deb
ADD --checksum=sha256:315500f13c5e74bffd953a7aa4ee5a524dfc3e01f385556953f68eac2f5d13eb https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libuuid1_2.38.1-5+deb12u4_amd64.deb /updates/libuuid1.deb
ADD --checksum=sha256:ffb73d361b2761e273051eac749c924740f5c8023d2fefa18382ebc3be05f823 https://security.debian.org/debian-security/pool/updates/main/u/util-linux/mount_2.38.1-5+deb12u4_amd64.deb /updates/mount.deb
ADD --checksum=sha256:8ebae6da0fee123e5204defcf0726459b8b7780eebe51a2d9c0c7d7389674485 https://security.debian.org/debian-security/pool/updates/main/u/util-linux/util-linux_2.38.1-5+deb12u4_amd64.deb /updates/util-linux.deb
ADD --checksum=sha256:21b3b3e3cab69fa0eb0a0d7ff77845b66e0fc3aa7a685c289ad003e8077b0178 https://security.debian.org/debian-security/pool/updates/main/u/util-linux/util-linux-extra_2.38.1-5+deb12u4_amd64.deb /updates/util-linux-extra.deb
ADD --checksum=sha256:ac9301a38a247104e733d1237de1bf335f7a3c17d390dac7205552e6e5deca58 https://security.debian.org/debian-security/pool/updates/main/s/shadow/login_4.13.1+dfsg1-0+deb12u1_amd64.deb /updates/login.deb
ADD --checksum=sha256:f20781e7c046a253514c16d0d3ef2acf7961151952cf3d1e3b44f6d05a6f27f9 https://security.debian.org/debian-security/pool/updates/main/s/shadow/passwd_4.13.1+dfsg1-0+deb12u1_amd64.deb /updates/passwd.deb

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
    && dpkg --install /run/tuc-updates/libc6.deb /run/tuc-updates/libc-bin.deb \
    && dpkg --install /run/tuc-updates/libblkid1.deb /run/tuc-updates/libmount1.deb \
        /run/tuc-updates/libsmartcols1.deb /run/tuc-updates/libuuid1.deb \
    && dpkg --install /run/tuc-updates/bsdutils.deb /run/tuc-updates/mount.deb \
        /run/tuc-updates/util-linux-extra.deb /run/tuc-updates/util-linux.deb \
    && dpkg --install /run/tuc-updates/libpam0g.deb /run/tuc-updates/libpam-modules-bin.deb \
    && dpkg --install /run/tuc-updates/libpam-modules.deb /run/tuc-updates/libpam-runtime.deb \
        /run/tuc-updates/libzstd1.deb /run/tuc-updates/zlib1g.deb \
    && dpkg --install /run/tuc-updates/login.deb /run/tuc-updates/passwd.deb \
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
