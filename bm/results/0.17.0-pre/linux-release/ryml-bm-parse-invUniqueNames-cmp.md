## parse benchmark: invUniqueNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invUniqueNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invUniqueNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invUniqueNames

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invUniqueNames-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invUniqueNames-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invUniqueNames: MB/s](./ryml-bm-parse-invUniqueNames-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-invUniqueNames-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invUniqueNames: CPU time](./ryml-bm-parse-invUniqueNames-cmp-cpu_time_ms.png)](./ryml-bm-parse-invUniqueNames-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                parse benchmark: invUniqueNames                                 |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  198.30 |  32.08x | 3107.88% |        123.18 |       0.03x |     -96.88% |
| ryml.ievt_noresize  |  211.56 |  34.23x | 3322.53% |        115.45 |       0.03x |     -97.08% |
| ryml.tree           |  188.42 |  30.48x | 2948.12% |        129.64 |       0.03x |     -96.72% |
| libyaml_arena       |   41.17 |   6.66x |  565.98% |        593.33 |       0.15x |     -84.98% |
| libyaml_arena_reuse |   42.07 |   6.81x |  580.65% |        580.54 |       0.15x |     -85.31% |
| libfyaml_arena      |   20.94 |   3.39x |  238.80% |       1166.32 |       0.30x |     -70.48% |
| yamlcpp_arena       |    6.18 |   1.00x |    0.00% |       3951.46 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

