## parse benchmark: fr-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-fr-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-fr-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: fr-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-fr-plain-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-fr-plain-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-fr-plain: MB/s](./ryml-bm-parse-fr-plain-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-fr-plain-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-fr-plain: CPU time](./ryml-bm-parse-fr-plain-cmp-cpu_time_ms.png)](./ryml-bm-parse-fr-plain-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: fr-plain                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  288.06 |  28.51x | 2751.31% |          0.59 |       0.04x |     -96.49% |
| ryml.ievt_noresize  |  302.11 |  29.90x | 2890.33% |          0.57 |       0.03x |     -96.66% |
| ryml.tree           |  285.62 |  28.27x | 2727.15% |          0.60 |       0.04x |     -96.46% |
| libyaml_arena       |   59.28 |   5.87x |  486.74% |          2.88 |       0.17x |     -82.96% |
| libyaml_arena_reuse |   65.55 |   6.49x |  548.87% |          2.60 |       0.15x |     -84.59% |
| libfyaml_arena      |    1.09 |   0.11x |  -89.24% |        157.06 |       9.29x |     829.34% |
| yamlcpp_arena       |   10.10 |   1.00x |    0.00% |         16.90 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

