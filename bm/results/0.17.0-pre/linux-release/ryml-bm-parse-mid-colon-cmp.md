## parse benchmark: mid-colon

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-mid-colon-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-mid-colon-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: mid-colon

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-mid-colon-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-mid-colon-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-colon: MB/s](./ryml-bm-parse-mid-colon-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-mid-colon-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-colon: CPU time](./ryml-bm-parse-mid-colon-cmp-cpu_time_ms.png)](./ryml-bm-parse-mid-colon-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: mid-colon                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  362.29 |  35.47x | 3447.07% |          1.88 |       0.03x |     -97.18% |
| ryml.ievt_noresize  |  410.48 |  40.19x | 3918.96% |          1.66 |       0.02x |     -97.51% |
| ryml.tree           |  374.55 |  36.67x | 3567.17% |          1.81 |       0.03x |     -97.27% |
| libyaml_arena       |   58.34 |   5.71x |  471.23% |         11.65 |       0.18x |     -82.49% |
| libyaml_arena_reuse |   54.35 |   5.32x |  432.15% |         12.50 |       0.19x |     -81.21% |
| libfyaml_arena      |    0.08 |   0.01x |  -99.17% |       8049.93 |     120.98x |   11998.50% |
| yamlcpp_arena       |   10.21 |   1.00x |    0.00% |         66.54 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

