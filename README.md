# ihya-2027-translation

İhyâ 2027 kontrol deposu. Talimatlar, şemalar ve otomasyon için GitHub;
kaynaklar, tercüme ve canlı ilerleme için yalnızca Drive esas alınır.
[Agent kuralları](ARENA_AGENT_INSTRUCTIONS.md) · [Protokol](instructions/DRIVE_GITHUB_PROTOCOL.md)

## Yerel alan kontrolü (Python 3, ek paket yok)

```sh
python3 automation/validate_project_control.py state /tmp/PROJE_DURUMU.json
python3 automation/validate_project_control.py queue /tmp/CEVIRI_KUYRUGU.csv
python3 automation/validate_project_control.py queue /tmp/translation_queue.json
```

Depo dışındaki geçici kopyalarla çalışın. Betik Drive'a bağlanmaz, çeviri yapmaz;
yalnızca şemalardaki zorunlu alan, tür ve durumları denetler. Kuyruk JSON'da
nesne dizisi, CSV'de başlıklı UTF-8 tablodur. CSV'de dependencies bir JSON dizisi,
priority tam sayıdır. Henüz belirlenmeyen metin alanları boş bırakılabilir.
