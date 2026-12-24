## parse benchmark: combase

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-combase-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-combase-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: combase

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-combase-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-combase-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-combase: MB/s](./ryml-bm-parse-combase-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-combase-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-combase: CPU time](./ryml-bm-parse-combase-cmp-cpu_time_ms.png)](./ryml-bm-parse-combase-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: combase                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  292.88 |  28.07x | 2707.33% |        500.93 |       0.04x |     -96.44% |
| ryml.ievt_noresize  |  317.60 |  30.44x | 2944.27% |        461.95 |       0.03x |     -96.72% |
| ryml.tree           |  249.79 |  23.94x | 2294.33% |        587.34 |       0.04x |     -95.82% |
| libyaml_arena       |   78.06 |   7.48x |  648.25% |       1879.43 |       0.13x |     -86.64% |
| libyaml_arena_reuse |   78.60 |   7.53x |  653.36% |       1866.68 |       0.13x |     -86.73% |
| libfyaml_arena      |   39.28 |   3.77x |  276.53% |       3734.83 |       0.27x |     -73.44% |
| yamlcpp_arena       |   10.43 |   1.00x |    0.00% |      14062.88 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

