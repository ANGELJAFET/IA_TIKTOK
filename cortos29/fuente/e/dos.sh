# dos.sh IDS: brazos+trenzas y luego choques, solo de esas tomas
bash calcs.sh "$1" | tail -1; bash chq.sh "$1" 4
