## parse benchmark: invItems

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invItems-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invItems-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invItems

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invItems-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invItems-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invItems: MB/s](./ryml-bm-parse-invItems-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-invItems-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invItems: CPU time](./ryml-bm-parse-invItems-cmp-cpu_time_ms.png)](./ryml-bm-parse-invItems-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: invItems                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  174.09 |  32.60x | 3160.35% |        320.42 |       0.03x |     -96.93% |
| ryml.ievt_noresize  |  196.94 |  36.88x | 3588.40% |        283.24 |       0.03x |     -97.29% |
| ryml.tree           |  168.96 |  31.64x | 3064.31% |        330.15 |       0.03x |     -96.84% |
| libyaml_arena       |   44.24 |   8.28x |  728.49% |       1260.96 |       0.12x |     -87.93% |
| libyaml_arena_reuse |   45.35 |   8.49x |  749.35% |       1229.99 |       0.12x |     -88.23% |
| libfyaml_arena      |   16.97 |   3.18x |  217.77% |       3287.58 |       0.31x |     -68.53% |
| yamlcpp_arena       |    5.34 |   1.00x |    0.00% |      10446.94 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

