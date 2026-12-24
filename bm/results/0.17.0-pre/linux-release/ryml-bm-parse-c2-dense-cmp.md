## parse benchmark: c2-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-c2-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-c2-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: c2-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-c2-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-c2-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense: MB/s](./ryml-bm-parse-c2-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-c2-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense: CPU time](./ryml-bm-parse-c2-dense-cmp-cpu_time_ms.png)](./ryml-bm-parse-c2-dense-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: c2-dense                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  370.85 |  32.57x | 3156.78% |          1.78 |       0.03x |     -96.93% |
| ryml.ievt_noresize  |  383.47 |  33.68x | 3267.58% |          1.72 |       0.03x |     -97.03% |
| ryml.tree           |  373.95 |  32.84x | 3183.98% |          1.76 |       0.03x |     -96.95% |
| libyaml_arena       |  130.13 |  11.43x | 1042.77% |          5.06 |       0.09x |     -91.25% |
| libyaml_arena_reuse |  131.74 |  11.57x | 1056.89% |          5.00 |       0.09x |     -91.36% |
| libfyaml_arena      |    1.02 |   0.09x |  -91.09% |        649.11 |      11.22x |    1021.82% |
| yamlcpp_arena       |   11.39 |   1.00x |    0.00% |         57.86 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

