## parse benchmark: block

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-block-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-block-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: block

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-block-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-block-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-block: MB/s](./ryml-bm-parse-block-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-block-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-block: CPU time](./ryml-bm-parse-block-cmp-cpu_time_ms.png)](./ryml-bm-parse-block-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                     parse benchmark: block                                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  270.83 |  27.06x | 2606.14% |        301.60 |       0.04x |     -96.30% |
| ryml.ievt_noresize  |  295.80 |  29.56x | 2855.56% |        276.14 |       0.03x |     -96.62% |
| ryml.tree           |  270.91 |  27.07x | 2606.94% |        301.51 |       0.04x |     -96.31% |
| libyaml_arena       |   77.32 |   7.73x |  672.57% |       1056.42 |       0.13x |     -87.06% |
| libyaml_arena_reuse |   72.05 |   7.20x |  619.92% |       1133.69 |       0.14x |     -86.11% |
| libfyaml_arena      |   55.64 |   5.56x |  455.98% |       1467.96 |       0.18x |     -82.01% |
| yamlcpp_arena       |   10.01 |   1.00x |    0.00% |       8161.63 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

