#!/bin/bash
# usage: haraj_daily.sh <own_dir>   -> writes <own_dir>/daily/haraj_YYYY-MM-DD.csv (new phones only)
D="$1"; cd "$D" || exit 1; mkdir -p daily
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
T=$(date +%F); RAW=daily/raw_$T.jsonl; : > $RAW
q(){ python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$1"; }
for c in '' أبها الباحة الجوف الرياض الشرقيه الطايف القصيم المدينة تبوك جده جيزان حائل 'حفر الباطن' مكه الدمام الخبر نجران 'خميس مشيط' ينبع الاحساء الجبيل; do for t in 'شقق للايجار' 'شقق مفروشة' 'استراحات للايجار' 'بيوت للايجار'; do [ -z "$c" ] && p="$t" || p="${c}_$t"; curl -sSL -A "$UA" --max-time 25 "https://haraj.com.sa/tags/$(q "$p")" | python3 -I bin/hp.py >> $RAW; sleep 0.7; done; done
for c in الرياض جدة جده مكة مكه المدينة الدمام الخبر الطائف الطايف أبها ابها 'خميس مشيط' بريدة عنيزة تبوك حائل جازان جيزان نجران ينبع الجبيل الاحساء الهفوف القطيف الباحة العلا 'حفر الباطن' عرعر سكاكا رابغ القنفذة الظهران; do for t in 'شقق مفروشة' 'شقة مفروشة للايجار' 'شقق مفروشة يومي' 'استديو مفروش' 'شقة مؤثثة'; do curl -sSL -A "$UA" --max-time 25 "https://haraj.com.sa/search/$(q "$t $c")" | python3 -I bin/hp.py >> $RAW; sleep 0.7; done; done
OUT=daily/haraj_$T.csv
python3 -I bin/filter.py $RAW sent_phones.txt $OUT
