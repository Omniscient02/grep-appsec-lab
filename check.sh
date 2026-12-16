#!/usr/bin/env bash
# Проверка ответа: ./check.sh НОМЕР "ОТВЕТ"
# Ответы хранятся в виде хешей, чтобы не подсмотреть их случайно.

hashes=(
  84ea21a7ec1b2bf52b25efa72abe45d5828d87a75495c78f88246eb15e4c0446
  82d7a053647403925446bdd19e7953e775f803a2b11147b98e63ddefb35ae8e8
  d15c17f197923887c89673e88db5cd15c9e5c5ea15f1ce70a435932ec8c10958
  66095aee67755d4d47f7c152c3f81db626bdd50244b8a15f0b6f2d81f47e36f3
  79ca67ce851232ed91265efef2ea5ae259070267425f35605e6ba5b8627343c5
  ccfd95e75e9327b718cce7881eba0306d1c84abb9b87e3d147e656789b30bdd9
  495fec07222c0137e06fd476ae3a90d73dc5003f199ae9835570083fa0c0c723
  78667577a2532878e8a333e20e14a8c745cabf390035977fb4a28674641aed1b
  884e5ddbe59f8fae91f56f82862c5a2dc29bf5769dd6dc08767c409d2268232d
  aaafc8f80d2e6d2fd581e7aa6ccdc2d8bfaa78664a7a6217749c31f84d72445d
  f62e2509c8cb250a5938e079c987731f5c30e06dc7f564271c320a70322dbbc9
  d5c926cfcb435d6b80687fa7147427e4b1faad8261e91cc00a5d03e36e1846e7
  377cd2c1b9a6b36472f39e07a901aa42481c1b43cbad3f7e84ae37dc8af716ee
  bf99b0e342182492cf008df1f8f2415c1f7642815819a936abbe47c7497596d4
  5cfddb5d3fe92c23d73f92642aac408e4d0a17bea9ad3f18234b0af5dac0f835
  ce9c7e89d4af4430cf6584df8d2bdf2927d51dcbba13985d187115f1ce35a4f1
  5fab331e61d22959659d8a5357aedf98a7b62b5134bede92e4f87415ce31534e
  6a0fbed722db46e9d38e4400ae937a987e8daec1cf230bd6aafd6d1b2dbd1bd9
  608a896bf0c7dbd1b83951c9b1f133e923408dabb51518c1b9b75b710572552a
  cdf179532ea21192c08fa580974a9e71c7299e2e1f2b681b4a5049ecbd7df3f8
  bba87b04131700c72642302ce85647b998f3aec5362c5e5cde2196a365e43f07
  f316b08076d7f2dd2fb320c60c52c6656d4f7de86f45db4da381f6293957912d
  c0428d62f8635b07a481034237069820117a2c7d80697e4acb2a2169912b0730
  643a7899db12876957f7e13bab61e89e380d5532e4dbebb99dc40ad1af422c27
)

num="$1"
answer="$2"

if ! [[ "$num" =~ ^[1-9][0-9]?$ ]] || (( num > ${#hashes[@]} )) || [[ -z "$answer" ]]; then
  echo "Использование: ./check.sh НОМЕР \"ОТВЕТ\" (номер от 1 до ${#hashes[@]})"
  exit 2
fi

if command -v sha256sum >/dev/null; then
  hasher=(sha256sum)
else
  hasher=(shasum -a 256)
fi

clean=$(printf '%s' "$answer" | tr -d '[:space:]' | tr '[:upper:]' '[:lower:]')
result=$(printf 'grep-lab:%s:%s' "$num" "$clean" | "${hasher[@]}" | cut -d' ' -f1)

if [[ "$result" == "${hashes[num-1]}" ]]; then
  echo "Задание $num: верно"
else
  echo "Задание $num: пока неверно. Проверь формат ответа и команду."
  exit 1
fi
