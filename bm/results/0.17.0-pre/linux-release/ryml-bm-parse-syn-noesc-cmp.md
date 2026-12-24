## parse benchmark: syn-noesc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-syn-noesc-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-syn-noesc-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: syn-noesc

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-syn-noesc-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-syn-noesc-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-noesc: MB/s](./ryml-bm-parse-syn-noesc-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-syn-noesc-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-noesc: CPU time](./ryml-bm-parse-syn-noesc-cmp-cpu_time_ms.png)](./ryml-bm-parse-syn-noesc-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: syn-noesc                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  689.69 |  41.58x | 4057.59% |          1.38 |       0.02x |     -97.59% |
| ryml.ievt_noresize  |  632.70 |  38.14x | 3714.04% |          1.50 |       0.03x |     -97.38% |
| ryml.tree           |  610.64 |  36.81x | 3581.06% |          1.56 |       0.03x |     -97.28% |
| libyaml_arena       |   88.94 |   5.36x |  436.16% |         10.68 |       0.19x |     -81.35% |
| libyaml_arena_reuse |   90.09 |   5.43x |  443.10% |         10.55 |       0.18x |     -81.59% |
| libfyaml_arena      |    0.64 |   0.04x |  -96.14% |       1483.50 |      25.90x |    2490.10% |
| yamlcpp_arena       |   16.59 |   1.00x |    0.00% |         57.28 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

