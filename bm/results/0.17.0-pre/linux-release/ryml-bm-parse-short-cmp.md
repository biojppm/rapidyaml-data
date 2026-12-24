## parse benchmark: short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: short

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-short-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-short-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-short: MB/s](./ryml-bm-parse-short-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-short-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-short: CPU time](./ryml-bm-parse-short-cmp-cpu_time_ms.png)](./ryml-bm-parse-short-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                     parse benchmark: short                                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  150.98 |  26.69x | 2569.03% |          2.11 |       0.04x |     -96.25% |
| ryml.ievt_noresize  |  163.91 |  28.98x | 2797.65% |          1.94 |       0.03x |     -96.55% |
| ryml.tree           |  144.61 |  25.56x | 2456.48% |          2.20 |       0.04x |     -96.09% |
| libyaml_arena       |   47.89 |   8.47x |  746.64% |          6.65 |       0.12x |     -88.19% |
| libyaml_arena_reuse |   50.64 |   8.95x |  795.29% |          6.29 |       0.11x |     -88.83% |
| libfyaml_arena      |    0.04 |   0.01x |  -99.30% |       8034.40 |     142.70x |   14170.41% |
| yamlcpp_arena       |    5.66 |   1.00x |    0.00% |         56.30 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

