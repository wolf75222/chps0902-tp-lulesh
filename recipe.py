Stage0 += baseimage(image='ubuntu:22.04', _as='build')
Stage0 += apt_get(ospackages=['build-essential', 'g++', 'make', 'git', 'ca-certificates',
                              'openmpi-bin', 'libopenmpi-dev'])
Stage0 += shell(commands=[
    'git clone --depth 1 --branch 2.0.3 https://github.com/LLNL/LULESH.git /opt/LULESH',
    'cd /opt/LULESH && make CXX="mpicxx -DUSE_MPI=1"',
    'mkdir -p /opt/rt/app/bin /opt/rt/usr/bin /opt/rt/usr/lib/x86_64-linux-gnu',
    'cp /opt/LULESH/lulesh2.0 /opt/rt/app/bin/',
    'cp /usr/bin/orted /usr/bin/ssh /opt/rt/usr/bin/',
    'cp -a --parents /usr/lib/x86_64-linux-gnu/openmpi/lib /usr/lib/x86_64-linux-gnu/pmix2 '
    '/usr/share/openmpi /etc/openmpi /opt/rt',
    'find /opt/rt -type f -exec ldd {} + 2>/dev/null | awk \'/=> \\//{print $3}\' | sort -u '
    '| grep -vE \'/(libc|libm|libdl|libpthread|librt|libresolv|libstdc\\+\\+|libgcc_s|libz)\\.so\' '
    '| xargs -I{} cp -L {} /opt/rt/usr/lib/x86_64-linux-gnu/'])

Stage1 += baseimage(image='ubuntu:22.04', _as='runtime')
Stage1 += copy(_from='build', src='/opt/rt/', dest='/')
Stage1 += environment(variables={'OMP_NUM_THREADS': '1'})

# ENTRYPOINT fixe le binaire toujours execute ; CMD fournit les arguments par defaut,
# remplaces par ceux donnes au lancement (docker run IMAGE -s 12 -i 10).
Stage1 += raw(docker='ENTRYPOINT ["/app/bin/lulesh2.0"]')
Stage1 += raw(docker='CMD ["-s", "10", "-i", "10"]')
