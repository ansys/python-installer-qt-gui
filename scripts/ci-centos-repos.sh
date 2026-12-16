#!/bin/sh
# Use the CentOS Stream CDN for the enabled repositories in the CI image.
set -eu

repo_dir=${1:-/etc/yum.repos.d}
sed -i \
  -e '/^\[baseos\]$/,/^\[/s|^metalink=.*|baseurl=https://mirror.stream.centos.org/$stream/BaseOS/$basearch/os/|' \
  -e '/^\[appstream\]$/,/^\[/s|^metalink=.*|baseurl=https://mirror.stream.centos.org/$stream/AppStream/$basearch/os/|' \
  "$repo_dir/centos.repo"
sed -i \
  -e '/^\[extras-common\]$/,/^\[/s|^metalink=.*|baseurl=https://mirror.stream.centos.org/SIGs/$stream/extras/$basearch/extras-common/|' \
  "$repo_dir/centos-addons.repo"
