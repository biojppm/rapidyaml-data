#!/bin/bash -xe

srcdir=$1
dstdir=$2
[ -n "$srcdir" ] || exit 1
[ -n "$dstdir" ] || exit 1
[ -d $srcdir ] || exit 1
[ -d $dstdir ] || exit 1
srcdir=$(cd $srcdir ; pwd)
dstdir=$(cd $dstdir ; pwd)

( cd $srcdir ; fd -x cp {} $dstdir/. )
( cd $dstdir ; fdupes -rdN -f . )
