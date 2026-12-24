## parse benchmark: appveyor

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-appveyor-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-appveyor-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: appveyor

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-appveyor-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-appveyor-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-appveyor: MB/s](./ryml-bm-parse-appveyor-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-appveyor-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-appveyor: CPU time](./ryml-bm-parse-appveyor-cmp-cpu_time_ms.png)](./ryml-bm-parse-appveyor-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: appveyor                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  265.38 |  25.26x | 2425.97% |          0.01 |       0.04x |     -96.04% |
| ryml.ievt_noresize  |  284.08 |  27.04x | 2604.00% |          0.01 |       0.04x |     -96.30% |
| ryml.tree           |  266.04 |  25.32x | 2432.28% |          0.01 |       0.04x |     -96.05% |
| libyaml_arena       |   78.16 |   7.44x |  643.93% |          0.03 |       0.13x |     -86.56% |
| libyaml_arena_reuse |   72.95 |   6.94x |  594.36% |          0.03 |       0.14x |     -85.60% |
| libfyaml_arena      |   48.29 |   4.60x |  359.60% |          0.04 |       0.22x |     -78.24% |
| yamlcpp_arena       |   10.51 |   1.00x |    0.00% |          0.20 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

