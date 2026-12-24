## parse benchmark: colon-log

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-colon-log-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-colon-log-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: colon-log

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-colon-log-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-colon-log-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-log: MB/s](./ryml-bm-parse-colon-log-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-colon-log-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-log: CPU time](./ryml-bm-parse-colon-log-cmp-cpu_time_ms.png)](./ryml-bm-parse-colon-log-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: colon-log                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  409.81 |  31.41x | 3041.32% |          7.48 |       0.03x |     -96.82% |
| ryml.ievt_noresize  |  427.54 |  32.77x | 3177.27% |          7.17 |       0.03x |     -96.95% |
| ryml.tree           |  419.57 |  32.16x | 3116.14% |          7.30 |       0.03x |     -96.89% |
| libyaml_arena       |   98.98 |   7.59x |  658.72% |         30.95 |       0.13x |     -86.82% |
| libyaml_arena_reuse |  100.27 |   7.69x |  668.63% |         30.55 |       0.13x |     -86.99% |
| libfyaml_arena      |  183.87 |  14.09x | 1309.46% |         16.66 |       0.07x |     -92.91% |
| yamlcpp_arena       |   13.05 |   1.00x |    0.00% |        234.83 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

